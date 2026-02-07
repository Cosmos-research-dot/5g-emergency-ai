# START HERE - 5G Emergency AI Getting Started Guide

Welcome! This guide will help you understand and use the 5G Emergency Response Network AI system.

## What Is This?

**5G Emergency AI** is a complete AI system that helps emergency responders make better decisions:

- 🏥 **Predict patient outcomes** - Will they survive? Need ICU?
- 🚑 **Auto-assign triage** - Critical? High risk? Standard?
- 📊 **Forecast demand** - How many calls coming next hour?
- 🏨 **Check hospital capacity** - Where should we take them?
- 👥 **Optimize crews** - Who's best for this patient?
- 🚨 **Detect anomalies** - Is something wrong with this data?

## Quick Start (5 minutes)

### 1. Prerequisites
- Docker & Docker Compose installed
- 8GB RAM available
- 2GB disk space

### 2. Start the System
```bash
cd 5g-emergency-ai
docker-compose up
```

The system will start:
- API Server: http://localhost:3000
- Database: http://localhost:5432
- Cache: http://localhost:6379
- Monitoring: http://localhost:9091 (Prometheus)
- Dashboard: http://localhost:3001 (Grafana)

### 3. Test an Endpoint
```bash
curl -X POST http://localhost:3000/api/predict/outcome \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "P001",
    "age": 65,
    "gender": 0,
    "heart_rate": 95,
    "systolic_bp": 140,
    "diastolic_bp": 85,
    "oxygen_saturation": 96,
    "temperature": 37.5,
    "respiratory_rate": 18,
    "medical_history": 1,
    "response_time": 8,
    "hospital_specialty_match": 0.9,
    "transport_time": 12
  }'
```

You should get back:
```json
{
  "risk_score": 45,
  "mortality_risk_percent": "18.00",
  "icu_probability": "15.75",
  "predicted_outcome": "Medium Risk",
  ...
}
```

## Understanding the Models

### Model 1: Outcome Predictor 🎯
**What it does**: Predicts if patient will survive, need ICU, or die

**How to use**:
1. Collect patient vitals
2. Send to `/api/predict/outcome`
3. Get back risk score (0-100)
4. Use to decide hospital destination

**Example**: 65-year-old with chest pain, low O2
- Risk Score: 75 (High Risk)
- Action: Rush to major hospital with cardiology

### Model 2: Triage Classifier 🏷️
**What it does**: Assigns triage level automatically

**Triage Levels**:
- **Critical** (Priority 1): Immediate threat to life
- **High** (Priority 2): Serious condition  
- **Medium** (Priority 3): Moderate symptoms
- **Low** (Priority 4): Minor injury/illness

**How to use**:
1. Observe patient vitals
2. Send to `/api/predict/triage`
3. Get triage level + hospital recommendation
4. Recommended interventions

**Example**: 55-year-old with O2 sat 85%, HR 150
- Triage: Critical
- Hospital: Trauma Center
- Actions: Immediate ALS, oxygen therapy, IV access

### Model 3: Demand Forecaster 📈
**What it does**: Predicts call volume for next hour

**How to use**:
1. Know the location (downtown, suburban, rural)
2. Know the hour (0-23)
3. Send to `/api/predict/demand`
4. Get predicted calls + confidence interval
5. Position ambulances accordingly

**Example**: Downtown area, 2:00 PM
- Predicted Calls: 12 per hour
- Recommend: 6 ambulances in position
- If exceeds 18 calls: Alert supervisor

## Common Use Cases

### Use Case 1: Dispatch Call
**Dispatcher receives 911 call**
```
Caller: "My father is having chest pain, shortness of breath"
Location: Downtown
Dispatcher Actions:
1. Ask vitals: HR 110, O2 sat 92%, BP 155/95
2. Send to /api/predict/triage
3. AI says: "High Priority - Recommend Major Hospital Cardiology"
4. Send nearest ambulance
5. Notify receiving hospital
6. Alert cardiac team to prepare
```

### Use Case 2: Paramedic En Route
**Paramedic updates vitals while transporting**
```
Patient: 65-year-old with chest pain
Initial vitals: HR 95, O2 96, BP 140/85
Send to /api/predict/outcome
AI says: "Medium Risk - Mortality 18%, ICU prob 16%"

5 minutes later, patient deteriorates:
New vitals: HR 140, O2 88, BP 180/110
Send updated vitals to /api/predict/outcome
AI says: "High Risk - Mortality 42%, ICU prob 38%"
Paramedic: "Update hospital - patient deteriorating"
```

### Use Case 3: Resource Planning
**EMS Manager planning staffing**
```
Next week forecast:
Monday evening: 18 calls downtown
Wednesday noon: 9 calls suburban
Friday night: 25 calls downtown
Weekend: 20 calls across all locations

Use /api/predict/demand for each location/hour
Recommendation: Extra crews Friday nights
Post-event review: Compare forecast vs actual
```

### Use Case 4: Hospital Integration
**Hospital receives predictions from ambulances**
```
Incoming ambulance info:
- AI Triage: Critical
- AI Risk Score: 78 (high mortality risk)
- Recommended destination: Cardiology ICU

Hospital Actions:
1. Check /api/predict/hospital-capacity
2. Cardiology ICU full - recommend neighboring hospital
3. Paramedic reroutes while 5 min away
4. Alternative hospital prepares team
5. Patient arrives to ready team
```

## Key Features Explained

### 🎯 Risk Scoring
```
Risk Score 0-100:
0-35:   Green  (Low Risk) - Standard care
35-65:  Yellow (Medium Risk) - Enhanced monitoring  
65-100: Red    (High Risk) - Critical intervention
```

### 🎓 Confidence Levels
Every prediction includes confidence (0-1.0):
- 0.95+ = Very confident, trust the prediction
- 0.80-0.95 = Confident, use as guide
- <0.80 = Low confidence, verify with clinical judgment

### 📱 Why Predictions?
1. **Speed**: Results in <100ms
2. **Consistency**: Same criteria for all patients
3. **Evidence**: Based on 2+ years of data
4. **Fairness**: Tested for demographic bias
5. **Transparency**: Shows key factors

### 🛡️ Safety Features
- **Override Always Possible**: Paramedic judgment overrides AI
- **Explainability**: Every prediction explains why
- **Limitations Clear**: Documents what model can't do
- **Edge Case Handling**: Tests extreme scenarios
- **Fallback Available**: Works without AI if system fails

## Configuration

### Environment Variables
See `.env.example` for all options:
```bash
cp .env.example .env
# Edit .env with your settings
docker-compose up
```

### Key Settings
- `NODE_ENV`: development/production
- `PORT`: API server port (default 3000)
- `DATABASE_URL`: PostgreSQL connection
- `MODEL_VERSION`: Which model version to use
- `LOG_LEVEL`: info/debug/error

### Database
PostgreSQL database automatically created with tables:
- `dispatches` - Incident records
- `vital_signs` - Timestamped vitals
- `outcomes` - Patient outcomes
- `predictions` - Prediction log (for accuracy tracking)
- `audit_log` - Privacy/compliance log

## Monitoring & Metrics

### Health Check
```bash
curl http://localhost:3000/health
```

Returns: Server status, timestamp, version

### Performance Metrics
Available at `http://localhost:9090` (Prometheus):
- Prediction latency (p50, p95, p99)
- Model accuracy rates
- API request volume
- Error rates
- Cache hit/miss

### Grafana Dashboards
Access at `http://localhost:3001` (user: admin, password: admin):
- Real-time prediction volume
- Accuracy by model type
- API health metrics
- System resource usage

## Development & Testing

### Run Tests
```bash
npm test                 # All tests
npm run test:coverage   # With coverage report
npm run test:watch      # Watch mode
```

### Train New Models
```bash