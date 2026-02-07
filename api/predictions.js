/**
 * Prediction algorithms for 5G Emergency Response Network
 * Helper functions for calculating risk scores, triage levels, etc.
 */

/**
 * Calculate patient outcome risk score (0-100)
 */
function calculateOutcomeRisk(patientData) {
  let riskScore = 0;
  
  // Age factor (0-20)
  const age = patientData.age || 50;
  if (age > 75) riskScore += 20;
  else if (age > 60) riskScore += 15;
  else if (age > 45) riskScore += 8;
  
  // Heart rate factor (0-15)
  const hr = patientData.heart_rate || 80;
  if (hr > 140 || hr < 50) riskScore += 15;
  else if (hr > 120 || hr < 60) riskScore += 10;
  else if (hr > 100 || hr < 70) riskScore += 5;
  
  // Blood pressure factor (0-15)
  const sbp = patientData.systolic_bp || 120;
  const dbp = patientData.diastolic_bp || 80;
  if (sbp > 180 || sbp < 90 || dbp > 110 || dbp < 50) riskScore += 15;
  else if (sbp > 160 || sbp < 100) riskScore += 10;
  
  // Oxygen saturation factor (0-20)
  const o2 = patientData.oxygen_saturation || 95;
  if (o2 < 85) riskScore += 20;
  else if (o2 < 90) riskScore += 15;
  else if (o2 < 94) riskScore += 8;
  
  // Temperature factor (0-10)
  const temp = patientData.temperature || 37;
  if (temp > 39.5 || temp < 35) riskScore += 10;
  else if (temp > 38.5 || temp < 36) riskScore += 5;
  
  // Respiratory rate factor (0-10)
  const rr = patientData.respiratory_rate || 16;
  if (rr > 30 || rr < 8) riskScore += 10;
  else if (rr > 25 || rr < 10) riskScore += 5;
  
  // Medical history (0-10)
  if (patientData.medical_history) riskScore += 10;
  
  // Response time factor (0-5)
  const responseTime = patientData.response_time || 8;
  if (responseTime > 20) riskScore += 5;
  else if (responseTime > 15) riskScore += 3;
  
  // Ensure score is between 0-100
  return Math.min(100, Math.max(0, riskScore));
}

/**
 * Generate outcome recommendation
 */
function generateOutcomeRecommendation(riskScore) {
  if (riskScore > 70) {
    return {
      priority: 'CRITICAL',
      actions: [
        'Immediate hospital transport',
        'Advanced life support en route',
        'Notify hospital of critical patient',
        'Consider bypass low-capability hospitals'
      ]
    };
  } else if (riskScore > 45) {
    return {
      priority: 'HIGH',
      actions: [
        'Expedited transport',
        'Continuous monitoring',
        'Hospital pre-notification',
        'Consider specialty hospitals'
      ]
    };
  } else {
    return {
      priority: 'STANDARD',
      actions: [
        'Routine transport',
        'Regular monitoring',
        'Hospital pre-alert when available'
      ]
    };
  }
}

/**
 * Calculate triage level based on vitals
 */
function calculateTriageLevel(patientData) {
  const hr = patientData.heart_rate || 80;
  const sbp = patientData.systolic_bp || 120;
  const o2 = patientData.oxygen_saturation || 95;
  const rr = patientData.respiratory_rate || 16;
  const age = patientData.age || 50;
  
  // Count critical indicators
  let criticalIndicators = 0;
  let highIndicators = 0;
  
  // Critical indicators
  if (o2 < 90 || hr > 140 || hr < 40 || sbp < 80 || sbp > 200 || rr > 30 || rr < 8) {
    criticalIndicators++;
  }
  
  // High indicators
  if (o2 < 94 || hr > 120 || hr < 50 || sbp > 180 || sbp < 90 || rr > 25 || rr < 10) {
    highIndicators++;
  }
  
  let level, priority, hospital, interventions;
  
  if (criticalIndicators > 0) {
    level = 'Critical';
    priority = 1;
    hospital = 'Trauma Center / Specialty Hospital';
    interventions = ['Immediate ALS', 'Establish IV access', 'Continuous monitoring', 'Oxygen therapy'];
  } else if (highIndicators > 1 || (patientData.condition_cardiac && o2 < 95)) {
    level = 'High';
    priority = 2;
    hospital = 'Major Hospital';
    interventions = ['ALS assessment', 'Vital sign monitoring', 'Oxygen if needed', 'IV access consideration'];
  } else if (o2 < 96 || hr > 100 || sbp > 160) {
    level = 'Medium';
    priority = 3;
    hospital = 'General Hospital';
    interventions = ['BLS with ALS backup', 'Monitoring', 'Comfort measures'];
  } else {
    level = 'Low';
    priority = 4;
    hospital = 'Any Capable Hospital';
    interventions = ['BLS assessment', 'Transportation', 'Continued monitoring'];
  }
  
  return {
    level: level,
    priority: priority,
    hospital: hospital,
    interventions: interventions,
    escalationRisk: criticalIndicators > 0 ? 'High' : highIndicators > 0 ? 'Medium' : 'Low'
  };
}

/**
 * Calculate demand forecast
 */
function calculateDemandForecast(location, hour) {
  // Base demand varies by location
  const locationDemand = {
    'downtown': 12,
    'suburban': 8,
    'rural': 4
  };
  
  // Hour factors (peak hours)
  const hourFactors = {
    0: 0.6, 1: 0.5, 2: 0.5, 3: 0.5, 4: 0.6, 5: 0.8,
    6: 1.2, 7: 1.5, 8: 1.4, 9: 1.3, 10: 1.2, 11: 1.2,
    12: 1.3, 13: 1.2, 14: 1.1, 15: 1.3, 16: 1.4, 17: 1.5,
    18: 1.4, 19: 1.3, 20: 1.2, 21: 1.1, 22: 0.9, 23: 0.7
  };
  
  const baseDemand = locationDemand[location] || 8;
  const hourFactor = hourFactors[hour] || 1.0;
  
  // Current seasonal factor (example)
  const now = new Date();
  const month = now.getMonth() + 1;
  const seasonalFactor = month >= 11 || month <= 2 ? 1.15 : 1.0;
  
  const predicted = Math.round(baseDemand * hourFactor * seasonalFactor);
  const std = Math.max(2, Math.round(predicted * 0.2));
  
  return {
    predicted: predicted,
    std: std,
    seasonal: seasonalFactor,
    traffic: 1.0,
    historical: []
  };
}

/**
 * Calculate hospital capacity forecast
 */
function calculateHospitalCapacity(hospitalId, hoursAhead) {
  // Simulated capacity data
  const baseCapacity = {
    'H001': { total: 50, occupied: 35, ed_wait: 45 },
    'H002': { total: 100, occupied: 65, ed_wait: 60 },
    'H003': { total: