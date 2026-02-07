# API Documentation - 5G Emergency AI

## Base URL
```
http://localhost:3000/api
```

## Authentication
All endpoints require an API key (in production):
```
Authorization: Bearer YOUR_API_KEY
```

## Rate Limiting
- 100 requests per 15 minutes per IP
- Returns `429 Too Many Requests` when exceeded

---

## 1. Patient Outcome Prediction

**Endpoint**: `POST /predict/outcome`

**Purpose**: Predict patient survival probability, ICU need, or mortality risk

**Request**:
```json
{
  "patient_id": "P001",
  "age": 65,
  "gender": 0,
  "medical_history": 1,
  "condition_cardiac": 1,
  "condition_trauma": 0,
  "condition_stroke": 0,
  "condition_respiratory": 0,
  "heart_rate": 95,
  "systolic_bp": 140,
  "diastolic_bp": 85,
  "oxygen_saturation": 96,
  "temperature": 37.5,
  "respiratory_rate": 18,
  "response_time": 8,
  "hospital_specialty_match": 0.9,
  "transport_time": 12
}
```

**Required Fields**:
- age (18-95)
- gender (0=M, 1=F)
- heart_rate (40-180)
- systolic_bp (70-220)
- diastolic_bp (40-140)
- oxygen_saturation (60-100)
- temperature (35-41)
- respiratory_rate (8-40)

**Response**:
```json
{
  "timestamp": "2024-02-07T15:00:00.000Z",
  "patient_id": "P001",
  "risk_score": 45,
  "mortality_risk_percent": "18.00",
  "icu_probability": "15.75",
  "predicted_outcome": "Medium Risk",
  "confidence": 0.85,
  "recommendation": {
    "priority": "HIGH",
    "actions": [
      "Expedited transport",
      "Continuous monitoring",
      "Hospital pre-notification",
      "Consider specialty hospitals"
    ]
  },
  "vital_signs": {
    "hr": 95,
    "bp": "140/85",
    "o2_sat": 96,
    "temp": 37.5,
    "rr": 18
  }
}
```

**Risk Categories**:
- Low Risk (0-35): Standard care
- Medium Risk (35-65): Enhanced monitoring
- High Risk (65-100): Critical intervention

**Status Codes**:
- `200 OK`: Prediction successful
- `400 Bad Request`: Missing/invalid fields
- `500 Server Error`: Processing error

---

## 2. Triage Classification

**Endpoint**: `POST /predict/triage`

**Purpose**: Auto-assign triage level and recommend hospital type

**Request**:
```json
{
  "patient_id": "P002",
  "age": 55,
  "heart_rate": 150,
  "systolic_bp": 95,
  "diastolic_bp": 55,
  "oxygen_saturation": 85,
  "temperature": 38.5,
  "respiratory_rate": 32,
  "medical_history": 1,
  "condition_cardiac": 1,
  "paramedic_triage": "High"
}
```

**Response**:
```json
{
  "timestamp": "2024-02-07T15:00:00.000Z",
  "patient_id": "P002",
  "triage_level": "Critical",
  "triage_priority": 1,
  "hospital_recommendation": "Trauma Center / Specialty Hospital",
  "recommended_interventions": [
    "Immediate ALS",
    "Establish IV access",
    "Continuous monitoring",
    "Oxygen therapy"
  ],
  "escalation_risk": "High",
  "validation": {
    "agrees_with_paramedic": true,
    "confidence": 0.87
  }
}
```

**Triage Levels**:
- `Critical` (Priority 1): Immediate life threat
- `High` (Priority 2): Serious condition
- `Medium` (Priority 3): Moderate symptoms
- `Low` (Priority 4): Minor injury/illness

---

## 3. Demand Forecasting

**Endpoint**: `POST /predict/demand`

**Purpose**: Forecast emergency call volume

**Request**:
```json
{
  "location": "downtown",
  "hour": 14,
  "include_historical": false
}
```

**Required Fields**:
- location: `downtown` | `suburban` | `rural`
- hour: 0-23

**Response**:
```json
{
  "timestamp": "2024-02-07T15:00:00.000Z",
  "location": "downtown",
  "hour": 14,
  "predicted_calls_next_hour": 12,
  "confidence_interval": {
    "lower": 10,
    "upper": 14
  },
  "seasonal_factor": 1.15,
  "traffic_impact": 1.0,
  "recommended_ambulances": 6,
  "alert_if_exceeds": 18,
  "historical_data": []
}
```

**Peak Hours**: 6-8am, 3-5pm (rush hour effect)
**Weekend**: +20% demand increase
**Seasonal**: Winter (+15%), Summer (-15%)

---

## 4. Hospital Capacity Prediction

**Endpoint**: `POST /predict/hospital-capacity`

**Purpose**: Forecast hospital bed availability

**Request**:
```json
{
  "hospital_id": "H001",
  "hours_ahead": 4
}
```

**Response**:
```json
{
  "timestamp": "2024-02-07T15:00:00.000Z",
  "hospital_id": "H001",
  "forecast_hours": 4,
  "beds_available": 15,
  "beds_total": 50,
  "capacity_percentage": "70.00",
  "ed_wait_time_minutes": 45,
  "is_accepting_patients": true,
  "alert_level": "Green",
  "recommended_alternatives": ["H003", "H005"],
  "peak_time": "15:00"
}
```

**Alert Levels**:
- `Green`: <70% capacity
- `Yellow`: 70-85% capacity
- `Red`: >85% capacity (may redirect)

---

## 5. Crew Optimization

**Endpoint**: `POST /predict/crew`

**Purpose**: Recommend paramedic crew assignment

**Request**:
```json
{
  "patient_conditions": ["cardiac", "trauma"],
  "required_skills": ["ALS", "trauma"],
  "available_paramedics": [
    {"id": "PM001", "skills": ["ALS", "cardiac"], "fatigue": 0.3},
    {"id": "PM002", "skills": ["BLS"], "fatigue": 0.8}
  ],
  "response_time": 5
}
```

**Response**:
```json
{
  "timestamp": "2024-02-07T15:00:00.000Z",
  "recommended_crew": ["PM001", "PM003"],
  "crew_composition": {
    "als_paramedics": 1,
    "bls_paramedics": 1,
    "specialists": ["cardiac"]
  },
  "confidence": 0.91,
  "alternative_crews": [["PM003", "PM004"]]
}
```

---

## 6. Anomaly Detection

**Endpoint**: `POST /detect/anomalies`

**Purpose**: Identify unusual patterns or data quality issues

**Request**:
```json
{
  "vital_signs": {
    "heart_rate": 250,
    "systolic_bp": 45,
    "oxygen_saturation": 15
  },
  "timestamp": "2024-02-07T15:00:00.000Z"
}
```

**Response**:
```json
{
  "timestamp": "2024-02-07T15:00:00.000Z",
  "anomalies_detected": [
    {
      "type": "extreme_vital",
      "field": "heart_rate",
      "value": 250,
      "severity": "critical",
      "action": "verify_equipment"
    },
    {
      "type": "impossible_vital",
      "field": "oxygen_saturation",
      "value": 15,
      "severity": "critical",
      "action": "data_entry_error"
    }
  ],
  "overall_data_quality": "