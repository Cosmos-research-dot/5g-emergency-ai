#!/usr/bin/env python3
"""
Main training script for all ML models
Generates synthetic data and trains models
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data_generator import SyntheticDataGenerator
from models import PatientOutcomePredictor, TriageClassifier, DemandForecaster
from sklearn.model_selection import train_test_split
import pandas as pd
import json
from datetime import datetime
import numpy as np

def train_outcome_predictor():
    """Train patient outcome predictor"""
    print("\n" + "="*60)
    print("TRAINING: Patient Outcome Predictor (Logistic Regression)")
    print("="*60)
    
    # Generate data
    gen = SyntheticDataGenerator(seed=42)
    df = gen.generate_patient_dataset(n_samples=2000)
    
    # Prepare features
    predictor = PatientOutcomePredictor()
    X = predictor.prepare_features(df)
    y = df['outcome']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Train
    predictor.train(X_train, y_train)
    
    # Evaluate
    metrics = predictor.evaluate(X_test, y_test)
    print(f"\nMetrics:")
    for metric, value in metrics.items():
        print(f"  {metric}: {value:.4f}")
    
    # Save
    os.makedirs('models', exist_ok=True)
    predictor.save('models')
    print(f"\n✓ Model saved to models/")
    
    return metrics

def train_triage_classifier():
    """Train triage classifier"""
    print("\n" + "="*60)
    print("TRAINING: Triage Classifier (Random Forest)")
    print("="*60)
    
    # Generate data
    gen = SyntheticDataGenerator(seed=42)
    df = gen.generate_patient_dataset(n_samples=2000)
    
    # Prepare features
    classifier = TriageClassifier(n_estimators=100)
    X = classifier.prepare_features(df)
    y = df['triage_level']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Train
    classifier.train(X_train, y_train)
    
    # Evaluate
    metrics = classifier.evaluate(X_test, y_test)
    print(f"\nMetrics:")
    for metric, value in metrics.items():
        print(f"  {metric}: {value:.4f}")
    
    # Feature importance
    importance = classifier.get_feature_importance()
    print(f"\nTop 5 Important Features:")
    top_features = sorted(importance.items(), key=lambda x: x[1], reverse=True)[:5]
    for feature, imp in top_features:
        print(f"  {feature}: {imp:.4f}")
    
    # Save
    os.makedirs('models', exist_ok=True)
    classifier.save('models')
    print(f"\n✓ Model saved to models/")
    
    return metrics

def train_demand_forecaster():
    """Train demand forecasting model"""
    print("\n" + "="*60)
    print("TRAINING: Demand Forecaster (LSTM Neural Network)")
    print("="*60)
    
    try:
        # Generate data
        gen = SyntheticDataGenerator(seed=42)
        demand_df = gen.generate_demand_dataset(n_days=730)
        
        # Use call volumes as time series
        data = demand_df['call_volume'].values
        
        # Initialize forecaster
        forecaster = DemandForecaster(sequence_length=24)
        
        # Prepare sequences
        X, y = forecaster.prepare_sequences(data)
        
        # Split data
        split_idx = int(len(X) * 0.8)
        X_train, X_test = X[:split_idx], X[split_idx:]
        y_train, y_test = y[:split_idx], y[split_idx:]
        
        print(f"Training set size: {X_train.shape[0]}")
        print(f"Test set size: {X_test.shape[0]}")
        
        # Build and train
        forecaster.build_model((X_train.shape[1], 1))
        if forecaster.model:
            print("\nTraining LSTM model...")
            history = forecaster.train(X_train, y_train, epochs=30, batch_size=32)
            
            # Evaluate
            y_pred = forecaster.predict(X_test)
            mape = np.mean(np.abs((y_test - y_pred) / (y_test + 1))) * 100
            
            print(f"\nMetrics:")
            print(f"  MAPE: {mape:.2f}%")
            
            # Save
            os.makedirs('models', exist_ok=True)
            forecaster.save('models')
            print(f"\n✓ Model saved to models/")
            
            return {'mape': mape}
        else:
            print("TensorFlow not available - skipping LSTM training")
            return {'error': 'TensorFlow unavailable'}
            
    except Exception as e:
        print(f"Error training demand forecaster: {e}")
        return {'error': str(e)}

def main():
    """Train all models"""
    print("\n" + "#"*60)
    print("# 5G EMERGENCY RESPONSE NETWORK - AI MODEL TRAINING")
    print("#"*60)
    
    results = {
        'timestamp': datetime.now().isoformat(),
        'models': {}
    }
    
    # Train models
    results['models']['outcome_predictor'] = train_outcome_predictor()
    results['models']['triage_classifier'] = train_triage_classifier()
    results['models']['demand_forecaster'] = train_demand_forecaster()
    
    # Save results
    with open('models/training_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print("\n" + "#"*60)
    print("# TRAINING COMPLETE")
    print("#"*60)
    print(f"\nResults saved to models/training_results.json")
    
    return results

if __name__ == '__main__':
    main()
