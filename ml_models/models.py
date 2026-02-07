"""
ML Models for 5G Emergency Response Network
- Patient Outcome Predictor (Logistic Regression)
- Triage Classifier (Random Forest)
- Demand Forecaster (LSTM Neural Network)
"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
import joblib
import json
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class PatientOutcomePredictor:
    """Logistic Regression model for patient outcome prediction"""
    
    def __init__(self):
        self.model = LogisticRegression(max_iter=1000, random_state=42)
        self.scaler = StandardScaler()
        self.feature_names = None
        self.metrics = {}
        
    def prepare_features(self, df):
        """Prepare features for prediction"""
        features = [
            'age', 'gender', 'medical_history',
            'condition_cardiac', 'condition_trauma', 'condition_stroke', 
            'condition_respiratory', 'condition_other',
            'heart_rate', 'systolic_bp', 'diastolic_bp', 
            'oxygen_saturation', 'temperature', 'respiratory_rate',
            'response_time', 'hospital_specialty_match', 'transport_time'
        ]
        self.feature_names = features
        return df[features]
    
    def train(self, X_train, y_train):
        """Train the model"""
        X_scaled = self.scaler.fit_transform(X_train)
        self.model.fit(X_scaled, y_train)
        
    def predict(self, X):
        """Make predictions"""
        X_scaled = self.scaler.transform(X)
        return self.model.predict(X_scaled)
    
    def predict_proba(self, X):
        """Get prediction probabilities"""
        X_scaled = self.scaler.transform(X)
        return self.model.predict_proba(X_scaled)
    
    def evaluate(self, X_test, y_test):
        """Evaluate model performance"""
        y_pred = self.predict(X_test)
        y_proba = self.predict_proba(X_test)
        
        self.metrics = {
            'accuracy': float(accuracy_score(y_test, y_pred)),
            'precision': float(precision_score(y_test, y_pred, average='weighted', zero_division=0)),
            'recall': float(recall_score(y_test, y_pred, average='weighted', zero_division=0)),
            'f1': float(f1_score(y_test, y_pred, average='weighted', zero_division=0)),
            'roc_auc': float(roc_auc_score(y_test, y_proba[:, 1], multi_class='ovr'))
        }
        return self.metrics
    
    def save(self, path):
        """Save model and scaler"""
        joblib.dump(self.model, f"{path}/outcome_predictor.joblib")
        joblib.dump(self.scaler, f"{path}/outcome_scaler.joblib")
        
    def load(self, path):
        """Load model and scaler"""
        self.model = joblib.load(f"{path}/outcome_predictor.joblib")
        self.scaler = joblib.load(f"{path}/outcome_scaler.joblib")


class TriageClassifier:
    """Random Forest model for triage classification"""
    
    def __init__(self, n_estimators=100):
        self.model = RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=15,
            random_state=42,
            n_jobs=-1
        )
        self.scaler = StandardScaler()
        self.feature_names = None
        self.metrics = {}
        
    def prepare_features(self, df):
        """Prepare features for triage"""
        features = [
            'age', 'heart_rate', 'systolic_bp', 'diastolic_bp',
            'oxygen_saturation', 'temperature', 'respiratory_rate',
            'condition_cardiac', 'condition_trauma', 'condition_stroke',
            'condition_respiratory', 'medical_history'
        ]
        self.feature_names = features
        return df[features]
    
    def train(self, X_train, y_train):
        """Train the model"""
        X_scaled = self.scaler.fit_transform(X_train)
        self.model.fit(X_scaled, y_train)
        
    def predict(self, X):
        """Make predictions"""
        X_scaled = self.scaler.transform(X)
        return self.model.predict(X_scaled)
    
    def predict_proba(self, X):
        """Get prediction probabilities"""
        X_scaled = self.scaler.transform(X)
        return self.model.predict_proba(X_scaled)
    
    def evaluate(self, X_test, y_test):
        """Evaluate model performance"""
        y_pred = self.predict(X_test)
        
        self.metrics = {
            'accuracy': float(accuracy_score(y_test, y_pred)),
            'precision': float(precision_score(y_test, y_pred, average='weighted', zero_division=0)),
            'recall': float(recall_score(y_test, y_pred, average='weighted', zero_division=0)),
            'f1': float(f1_score(y_test, y_pred, average='weighted', zero_division=0))
        }
        return self.metrics
    
    def get_feature_importance(self):
        """Get feature importance"""
        return dict(zip(self.feature_names, self.model.feature_importances_))
    
    def save(self, path):
        """Save model"""
        joblib.dump(self.model, f"{path}/triage_classifier.joblib")
        joblib.dump(self.scaler, f"{path}/triage_scaler.joblib")
        
    def load(self, path):
        """Load model"""
        self.model = joblib.load(f"{path}/triage_classifier.joblib")
        self.scaler = joblib.load(f"{path}/triage_scaler.joblib")


class DemandForecaster:
    """LSTM-based demand forecasting model"""
    
    def __init__(self, sequence_length=24):
        try:
            from tensorflow import keras
            from tensorflow.keras import layers
            self.keras = keras
            self.layers = layers
            self.sequence_length = sequence_length
            self.model = None
            self.scaler = StandardScaler()
            self.metrics = {}
        except ImportError:
            print("TensorFlow not available, using fallback")
            self.keras = None
            
    def prepare_sequences(self, data, sequence_length=None):
        """Prepare sequences for LSTM"""
        if sequence_length is None:
            sequence_length = self.sequence_length
            
        X, y = [], []
        for i in range(len(data) - sequence_length):
            X.append(data[i:i+sequence_length])
            y.append(data[i+sequence_length])
        
        return np.array(X), np.array(y)
    
    def build_model(self, input_shape):
        """Build LSTM model"""
        if self.keras is None:
            return None
            
        model = self.keras.Sequential([
            self.layers.LSTM(64, activation='relu', input_shape=input_shape, return_sequences=True),
            self.layers.Dropout(0.2),
            self.layers.LSTM(32, activation='relu'),
            self.layers.Dropout(0.2),
            self.layers.Dense(16, activation='relu'),
            self.layers.Dense(1)
        ])
        
        model.compile(optimizer='adam', loss='mse', metrics=['mae'])
        self.model = model
        return model
    
    def train(self, X_train, y_train, epochs=50, batch_size=32):
        """Train the model"""
        if self.keras is None:
            return {'error': 'TensorFlow not available'}
            
        X_scaled = self.scaler.fit_transform(X_train.reshape(-1, 1))
        X_scaled = X_scaled.reshape(X_train.shape)
        
        history = self