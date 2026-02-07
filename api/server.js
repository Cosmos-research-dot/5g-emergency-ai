/**
 * 5G Emergency Response Network - AI API Server
 * Real-time prediction endpoints for patient outcomes, triage, demand forecasting
 */

const express = require('express');
const cors = require('cors');
const helmet = require('helmet');
const rateLimit = require('express-ratelimit');
const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const winston = require('winston');

// Initialize Express app
const app = express();
const PORT = process.env.PORT || 3000;

// Setup logging
const logger = winston.createLogger({
  level: 'info',
  format: winston.format.json(),
  transports: [
    new winston.transports.File({ filename: 'logs/error.log', level: 'error' }),
    new winston.transports.File({ filename: 'logs/combined.log' }),
    new winston.transports.Console()
  ]
});

// Middleware
app.use(helmet());
app.use(cors());
app.use(express.json({ limit: '10mb' }));

// Rate limiting
const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100 // limit each IP to 100 requests per windowMs
});
app.use('/api/', limiter);

// Health check endpoint
app.get('/health', (req, res) => {
  res.json({
    status: 'healthy',
    timestamp: new Date().toISOString(),
    version: '1.0.0'
  });
});

// ============================================================================
// PREDICTION ENDPOINTS
// ============================================================================

/**
 * POST /api/predict/outcome
 * Predict patient outcome (survive/ICU/mortality)
 */
app.post('/api/predict/outcome', (req, res) => {
  try {
    const patientData = req.body;
    
    // Validate required fields
    const requiredFields = [
      'age', 'gender', 'heart_rate', 'systolic_bp', 'diastolic_bp',
      'oxygen_saturation', 'temperature', 'respiratory_rate'
    ];
    
    const missing = requiredFields.filter(f => !(f in patientData));
    if (missing.length > 0) {
      return res.status(400).json({
        error: 'Missing required fields',
        missing: missing
      });
    }
    
    // Calculate risk score
    const riskScore = calculateOutcomeRisk(patientData);
    
    // Generate prediction
    const prediction = {
      timestamp: new Date().toISOString(),
      patient_id: patientData.patient_id || null,
      risk_score: riskScore,
      mortality_risk_percent: (riskScore * 0.4).toFixed(2),
      icu_probability: (riskScore * 0.35).toFixed(2),
      predicted_outcome: riskScore > 65 ? 'High Risk' : riskScore > 35 ? 'Medium Risk' : 'Low Risk',
      confidence: 0.85,
      recommendation: generateOutcomeRecommendation(riskScore),
      vital_signs: {
        hr: patientData.heart_rate,
        bp: `${patientData.systolic_bp}/${patientData.diastolic_bp}`,
        o2_sat: patientData.oxygen_saturation,
        temp: patientData.temperature,
        rr: patientData.respiratory_rate
      }
    };
    
    logger.info('Outcome prediction made', { patient_id: patientData.patient_id, risk_score: riskScore });
    
    res.json(prediction);
  } catch (error) {
    logger.error('Prediction error', { error: error.message });
    res.status(500).json({ error: 'Prediction failed' });
  }
});

/**
 * POST /api/predict/triage
 * Auto-assign triage level
 */
app.post('/api/predict/triage', (req, res) => {
  try {
    const patientData = req.body;
    
    const requiredFields = [
      'age', 'heart_rate', 'systolic_bp', 'diastolic_bp',
      'oxygen_saturation', 'temperature', 'respiratory_rate'
    ];
    
    const missing = requiredFields.filter(f => !(f in patientData));
    if (missing.length > 0) {
      return res.status(400).json({
        error: 'Missing required fields',
        missing: missing
      });
    }
    
    const triageLevel = calculateTriageLevel(patientData);
    
    const prediction = {
      timestamp: new Date().toISOString(),
      patient_id: patientData.patient_id || null,
      triage_level: triageLevel.level,
      triage_priority: triageLevel.priority,
      hospital_recommendation: triageLevel.hospital,
      recommended_interventions: triageLevel.interventions,
      escalation_risk: triageLevel.escalationRisk,
      validation: {
        agrees_with_paramedic: patientData.paramedic_triage ? 
          patientData.paramedic_triage === triageLevel.level : null,
        confidence: 0.87
      }
    };
    
    logger.info('Triage prediction made', { triage_level: triageLevel.level });
    
    res.json(prediction);
  } catch (error) {
    logger.error('Triage error', { error: error.message });
    res.status(500).json({ error: 'Triage assessment failed' });
  }
});

/**
 * POST /api/predict/demand
 * Forecast call volume for location/time
 */
app.post('/api/predict/demand', (req, res) => {
  try {
    const { location, hour, include_historical = false } = req.body;
    
    if (!location || hour === undefined) {
      return res.status(400).json({
        error: 'Missing required fields: location, hour'
      });
    }
    
    const forecast = calculateDemandForecast(location, hour);
    
    const prediction = {
      timestamp: new Date().toISOString(),
      location: location,
      hour: hour,
      predicted_calls_next_hour: forecast.predicted,
      confidence_interval: {
        lower: Math.max(0, forecast.predicted - forecast.std),
        upper: forecast.predicted + forecast.std
      },
      seasonal_factor: forecast.seasonal,
      traffic_impact: forecast.traffic,
      recommended_ambulances: Math.ceil(forecast.predicted / 2),
      alert_if_exceeds: forecast.predicted * 1.5,
      historical_data: include_historical ? forecast.historical : undefined
    };
    
    logger.info('Demand forecast made', { location, hour, predicted: forecast.predicted });
    
    res.json(prediction);
  } catch (error) {
    logger.error('Demand forecast error', { error: error.message });
    res.status(500).json({ error: 'Demand forecast failed' });
  }
});

/**
 * POST /api/predict/hospital-capacity
 * Forecast hospital bed availability
 */
app.post('/api/predict/hospital-capacity', (req, res) => {
  try {
    const { hospital_id, hours_ahead = 4 } = req.body;
    
    if (!hospital_id) {
      return res.status(400).json({
        error: 'Missing required field: hospital_id'
      });
    }
    
    const capacity = calculateHospitalCapacity(hospital_id, hours_ahead);
    
    const prediction = {
      timestamp: new Date().toISOString(),
      hospital_id: hospital_id,
      forecast_hours: hours_ahead,
      beds_available: capacity.beds_available,
      beds_total: capacity.beds_total,
      capacity_percentage: ((capacity.beds_total - capacity.beds_available) / capacity.beds_total * 100).toFixed(2),
      ed_wait_time_minutes: capacity.ed_wait,
      is_accepting_patients: capacity.beds_available > 5,
      alert_level: capacity.alert_level,
      recommended_alternatives: capacity.alternatives,
      peak_time: capacity.peak_time
    };
    
    logger.info('Hospital capacity forecast made', { hospital_id });
    
    res.json(prediction);
  } catch (error) {
    logger.error('Hospital capacity error', { error: error.message });
    res.status(500).json({ error: 'Hospital capacity forecast failed' });
  }
});

/**
 * POST /api/predict/crew-optimization
 * Recommend para