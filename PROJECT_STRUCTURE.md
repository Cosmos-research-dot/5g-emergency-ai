# Project Structure

## Directory Organization

```
5g-emergency-ai/
├── api/                          # Node.js Express API Server
│   ├── server.js                 # Main server entry point
│   ├── predictions.js            # Prediction algorithms
│   ├── routes/                   # API route handlers
│   │   ├── outcomes.js
│   │   ├── triage.js
│   │   ├── demand.js
│   │   ├── capacity.js
│   │   ├── crew.js
│   │   └── anomalies.js
│   └── middleware/               # Express middleware
│       ├── auth.js
│       ├── validation.js
│       └── errorHandler.js
│
├── ml_models/                    # Python ML Model Training
│   ├── data_generator.py         # Synthetic data generation
│   ├── models.py                 # ML model implementations
│   ├── data/                     # Data storage
│   │   ├── raw/                  # Original data
│   │   └── processed/            # Processed data
│   ├── scripts/                  # Training scripts
│   │   ├── train_models.py       # Main training script
│   │   ├── evaluate_models.py    # Model evaluation
│   │   └── deploy_models.py      # Model deployment
│   └── notebooks/                # Jupyter notebooks (development)
│
├── tests/                        # Test Suite
│   ├── predictions.test.js       # API endpoint tests
│   ├── models.test.py            # ML model tests
│   ├── integration.test.js       # End-to-end tests
│   └── performance.test.js       # Performance benchmarks
│
├── docs/                         # Documentation
│   ├── README.md                 # Main documentation
│   ├── API_DOCUMENTATION.md      # API reference
│   ├── ETHICS_AND_COMPLIANCE.md  # Ethics & privacy
│   ├── DATA_REQUIREMENTS.md      # Data collection guide
│   ├── INTEGRATION_GUIDE.md      # How to integrate
│   ├── DEPLOYMENT_GUIDE.md       # Deployment instructions
│   ├── MODEL_DOCUMENTATION.md    # ML model details
│   └── TROUBLESHOOTING.md        # Common issues
│
├── monitoring/                   # Monitoring & Metrics
│   ├── prometheus.yml            # Prometheus config
│   ├── alerts.yml                # Alert rules
│   └── grafana/                  # Grafana dashboards
│       └── dashboard.json
│
├── kubernetes/                   # Kubernetes manifests
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── configmap.yaml
│   ├── secret.yaml
│   └── hpa.yaml                  # Horizontal Pod Autoscaling
│
├── config/                       # Configuration files
│   ├── development.env
│   ├── production.env
│   └── staging.env
│
├── logs/                         # Application logs (gitignored)
│
├── models/                       # Trained ML models (gitignored)
│   ├── outcome_predictor.joblib
│   ├── outcome_scaler.joblib
│   ├── triage_classifier.joblib
│   ├── triage_scaler.joblib
│   ├── demand_forecaster.h5
│   ├── demand_scaler.joblib
│   └── training_results.json
│
├── package.json                  # Node.js dependencies
├── requirements.txt              # Python dependencies
├── Dockerfile                    # Docker image
├── docker-compose.yml            # Docker Compose config
├── .gitignore                    # Git ignore rules
├── .env.example                  # Environment variables template
├── LICENSE                       # MIT License
├── CONTRIBUTING.md               # Contribution guidelines
└── CHANGELOG.md                  # Version history
```

## Key Files

### Entry Points
- **API Server**: `api/server.js` - Starts the prediction API
- **Model Training**: `ml_models/scripts/train_models.py` - Trains ML models
- **Package Config**: `package.json` - Node.js dependencies

### Core ML Models
1. **Patient Outcome Predictor** (`ml_models/models.py::PatientOutcomePredictor`)
   - Logistic Regression for mortality/ICU risk
   - Input: 17 patient features
   - Output: Risk score 0-100

2. **Triage Classifier** (`ml_models/models.py::TriageClassifier`)
   - Random Forest for triage level assignment
   - Input: 12 vital sign + history features
   - Output: Triage level (Critical/High/Medium/Low)

3. **Demand Forecaster** (`ml_models/models.py::DemandForecaster`)
   - LSTM Neural Network for call volume prediction
   - Input: 24-hour historical call sequence
   - Output: Predicted calls next hour

### API Endpoints
- `POST /api/predict/outcome` - Predict patient risk
- `POST /api/predict/triage` - Auto-assign triage level
- `POST /api/predict/demand` - Forecast call volume
- `POST /api/predict/hospital-capacity` - Hospital bed forecast
- `POST /api/predict/crew` - Crew recommendations
- `POST /api/detect/anomalies` - Anomaly detection
- `GET /health` - Health check
- `GET /metrics` - Prometheus metrics

## Data Flow

```
Patient Vital Signs
        ↓
   Feature Engineering
        ↓
   ML Model Inference
        ↓
   Risk Scoring/Classification
        ↓
   Dashboard Display
   Paramedic Alert
   Hospital Notification
```

## Development Workflow

1. **Training** (Python)
   - Generate synthetic data
   - Feature engineering
   - Model training & evaluation
   - Save models

2. **Serving** (Node.js)
   - Load trained models
   - Expose REST API
   - Handle predictions
   - Log results

3. **Testing**
   - Unit tests (models + API)
   - Integration tests
   - Performance tests
   - Fairness audits

4. **Deployment**
   - Docker containerization
   - Kubernetes orchestration
   - Blue/green deployment
   - Monitoring & alerting

## Configuration

### Environment Variables
See `.env.example` for all available configurations.

Key variables:
- `NODE_ENV`: development/production
- `DATABASE_URL`: PostgreSQL connection
- `REDIS_URL`: Redis cache
- `MODEL_PATH`: Path to trained models
- `LOG_LEVEL`: Logging level

### Database Schema
Tables (created via migration):
- `dispatches` - Incident records
- `vital_signs` - Timestamped vitals
- `outcomes` - Patient outcomes
- `paramedics` - Staff information
- `hospitals` - Facility data
- `predictions` - Prediction log
- `audit_log` - Privacy/compliance log

## Dependencies

### Python (ML Training)
- scikit-learn: ML algorithms
- pandas: Data manipulation
- numpy: Numerical computing
- tensorflow/keras: Deep learning
- joblib: Model serialization

### Node.js (API Server)
- express: Web framework
- postgres: Database driver
- redis: Caching
- prom-client: Prometheus metrics
- winston: Logging
- joi: Request validation
- helmet: Security headers

## Testing Strategy

### Unit Tests
- ML model components
- Prediction functions
- Data validation

### Integration Tests
- API endpoint validation
- Database operations
- Cache operations

### Performance Tests
- Model inference speed (<100ms)
- API response time (<200ms)
- Concurrent request handling (1000+)

### Security Tests
- Input validation
- SQL injection prevention
- Rate limiting
- CORS validation

## Monitoring

### Metrics
- Prediction latency (p50, p95, p99)
- Model accuracy rates
- API request volume
- Error rates
- Cache hit/miss

### Alerts
- Prediction accuracy drops >5%
- API response time >500ms
- Error rate >1%
- Model inference failure
- Database connection loss

### Dashboards
- Real-time prediction volume
- Accuracy by model type
- API health metrics
- Demographic fairness metrics
- System resource usage

## Deployment

### Local Development
```bash
docker-compose up
```

### Production
```bash
# Deploy to Kubernetes
kubectl apply -f kubernetes/

# Or use cloud platform (AWS, GCP, Azure)
```

## Security Measures

1. **Data Privacy**
   - HIPAA-compliant de-identification
   - Encrypted data at rest/transit
   - Access control logging

2. **API Security**
   - API key authentication
   - Rate limiting
   - CORS restrictions
   - SQL injection prevention

3. **Deployment Security**
   - Security scanning
   - Secrets management
   - Network