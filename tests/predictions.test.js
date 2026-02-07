/**
 * Unit tests for prediction API
 */

const request = require('supertest');
const app = require('../api/server');

describe('Patient Outcome Prediction', () => {
  test('POST /api/predict/outcome - Valid prediction', async () => {
    const patientData = {
      patient_id: 'P001',
      age: 65,
      gender: 0,
      heart_rate: 95,
      systolic_bp: 140,
      diastolic_bp: 85,
      oxygen_saturation: 96,
      temperature: 37.5,
      respiratory_rate: 18,
      medical_history: 1
    };
    
    const res = await request(app)
      .post('/api/predict/outcome')
      .send(patientData)
      .expect(200);
    
    expect(res.body).toHaveProperty('risk_score');
    expect(res.body).toHaveProperty('mortality_risk_percent');
    expect(res.body).toHaveProperty('icu_probability');
    expect(res.body).toHaveProperty('predicted_outcome');
    expect(res.body.risk_score).toBeGreaterThanOrEqual(0);
    expect(res.body.risk_score).toBeLessThanOrEqual(100);
  });
  
  test('POST /api/predict/outcome - Missing required fields', async () => {
    const patientData = {
      patient_id: 'P001',
      age: 65
      // Missing other required fields
    };
    
    const res = await request(app)
      .post('/api/predict/outcome')
      .send(patientData)
      .expect(400);
    
    expect(res.body).toHaveProperty('error');
    expect(res.body).toHaveProperty('missing');
  });
});

describe('Triage Classification', () => {
  test('POST /api/predict/triage - Critical patient', async () => {
    const patientData = {
      patient_id: 'P002',
      age: 55,
      heart_rate: 150,
      systolic_bp: 95,
      diastolic_bp: 55,
      oxygen_saturation: 85,
      temperature: 38.5,
      respiratory_rate: 32
    };
    
    const res = await request(app)
      .post('/api/predict/triage')
      .send(patientData)
      .expect(200);
    
    expect(res.body.triage_level).toBe('Critical');
    expect(res.body.triage_priority).toBe(1);
  });
  
  test('POST /api/predict/triage - Low priority patient', async () => {
    const patientData = {
      patient_id: 'P003',
      age: 30,
      heart_rate: 75,
      systolic_bp: 120,
      diastolic_bp: 75,
      oxygen_saturation: 98,
      temperature: 37.0,
      respiratory_rate: 16
    };
    
    const res = await request(app)
      .post('/api/predict/triage')
      .send(patientData)
      .expect(200);
    
    expect(res.body.triage_level).toBe('Low');
    expect(res.body.triage_priority).toBe(4);
  });
});

describe('Demand Forecasting', () => {
  test('POST /api/predict/demand - Valid forecast', async () => {
    const forecastData = {
      location: 'downtown',
      hour: 14
    };
    
    const res = await request(app)
      .post('/api/predict/demand')
      .send(forecastData)
      .expect(200);
    
    expect(res.body).toHaveProperty('predicted_calls_next_hour');
    expect(res.body).toHaveProperty('confidence_interval');
    expect(res.body).toHaveProperty('recommended_ambulances');
  });
  
  test('POST /api/predict/demand - Missing location', async () => {
    const forecastData = {
      hour: 14
    };
    
    const res = await request(app)
      .post('/api/predict/demand')
      .send(forecastData)
      .expect(400);
    
    expect(res.body).toHaveProperty('error');
  });
});

describe('Hospital Capacity', () => {
  test('POST /api/predict/hospital-capacity - Valid forecast', async () => {
    const capacityData = {
      hospital_id: 'H001',
      hours_ahead: 4
    };
    
    const res = await request(app)
      .post('/api/predict/hospital-capacity')
      .send(capacityData)
      .expect(200);
    
    expect(res.body).toHaveProperty('beds_available');
    expect(res.body).toHaveProperty('beds_total');
    expect(res.body).toHaveProperty('capacity_percentage');
  });
});

describe('Health Check', () => {
  test('GET /health - Server is running', async () => {
    const res = await request(app)
      .get('/health')
      .expect(200);
    
    expect(res.body).toHaveProperty('status');
    expect(res.body.status).toBe('healthy');
  });
});
