"""
Synthetic data generator for 5G Emergency Response Network
Generates realistic patient data, vital signs, and outcomes
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import json
import os

class SyntheticDataGenerator:
    """Generate synthetic emergency medical data for model training"""
    
    def __init__(self, seed=42):
        np.random.seed(seed)
        self.seed = seed
        
    def generate_patient_dataset(self, n_samples=2000):
        """Generate patient dataset with outcomes"""
        data = {
            'patient_id': np.arange(n_samples),
            'age': np.random.normal(55, 20, n_samples).clip(18, 95),
            'gender': np.random.choice([0, 1], n_samples),  # 0=M, 1=F
            'medical_history': np.random.binomial(1, 0.4, n_samples),
            'condition_cardiac': np.random.binomial(1, 0.25, n_samples),
            'condition_trauma': np.random.binomial(1, 0.30, n_samples),
            'condition_stroke': np.random.binomial(1, 0.15, n_samples),
            'condition_respiratory': np.random.binomial(1, 0.20, n_samples),
            'condition_other': np.random.binomial(1, 0.10, n_samples),
            
            # Vital signs
            'heart_rate': np.random.normal(85, 25, n_samples).clip(40, 180),
            'systolic_bp': np.random.normal(135, 30, n_samples).clip(70, 220),
            'diastolic_bp': np.random.normal(85, 20, n_samples).clip(40, 140),
            'oxygen_saturation': np.random.normal(95, 5, n_samples).clip(60, 100),
            'temperature': np.random.normal(37.2, 1.2, n_samples).clip(35, 41),
            'respiratory_rate': np.random.normal(18, 5, n_samples).clip(8, 40),
            
            # Response time (minutes)
            'response_time': np.random.exponential(8, n_samples).clip(2, 45),
            
            # Hospital specialty match (0-1)
            'hospital_specialty_match': np.random.uniform(0.5, 1.0, n_samples),
            
            # Transport time (minutes)
            'transport_time': np.random.exponential(12, n_samples).clip(5, 60),
        }
        
        df = pd.DataFrame(data)
        
        # Generate outcomes based on risk factors
        df['outcome'] = self._generate_outcomes(df)
        df['triage_level'] = self._assign_triage(df)
        
        return df
    
    def _generate_outcomes(self, df):
        """
        Generate outcomes: 0=Survive, 1=ICU, 2=Mortality
        Based on vital signs and patient factors
        """
        outcomes = []
        
        for idx, row in df.iterrows():
            # Calculate risk factors
            age_risk = min(row['age'] / 80, 1.0) * 0.3
            hr_risk = abs(row['heart_rate'] - 70) / 70 * 0.2
            bp_systolic_risk = max(abs(row['systolic_bp'] - 120) / 120, 0) * 0.2
            o2_risk = max(100 - row['oxygen_saturation'], 0) / 40 * 0.2
            rr_risk = abs(row['respiratory_rate'] - 16) / 20 * 0.1
            
            total_risk = age_risk + hr_risk + bp_systolic_risk + o2_risk + rr_risk
            total_risk += row['medical_history'] * 0.1
            total_risk = min(total_risk, 1.0)
            
            # Assign outcome based on risk
            rand = np.random.random()
            if total_risk < 0.3:
                outcome = 0  # Survive
            elif total_risk < 0.7:
                outcome = 1 if rand > 0.4 else 0  # ICU or Survive
            else:
                outcome = 2 if rand > 0.3 else 1  # Mortality or ICU
            
            outcomes.append(outcome)
        
        return outcomes
    
    def _assign_triage(self, df):
        """Assign triage levels: 0=Low, 1=Medium, 2=High, 3=Critical"""
        triage_levels = []
        
        for idx, row in df.iterrows():
            if row['oxygen_saturation'] < 90 or row['heart_rate'] > 130:
                triage = 3  # Critical
            elif row['oxygen_saturation'] < 94 or row['heart_rate'] > 110:
                triage = 2  # High
            elif row['heart_rate'] > 100 or row['systolic_bp'] > 160:
                triage = 1  # Medium
            else:
                triage = 0  # Low
            
            triage_levels.append(triage)
        
        return triage_levels
    
    def generate_demand_dataset(self, n_days=730):
        """Generate historical demand data (2 years)"""
        dates = []
        hours = []
        locations = []
        call_volumes = []
        
        base_date = datetime.now() - timedelta(days=n_days)
        
        for day in range(n_days):
            for hour in range(24):
                current_date = base_date + timedelta(days=day, hours=hour)
                dates.append(current_date)
                hours.append(hour)
                
                # Seasonal variation
                month = current_date.month
                day_of_week = current_date.weekday()
                
                # Base demand varies by hour and day
                base_demand = 5
                hour_factor = {
                    0: 0.6, 1: 0.5, 2: 0.5, 3: 0.5, 4: 0.6, 5: 0.8,
                    6: 1.2, 7: 1.5, 8: 1.4, 9: 1.3, 10: 1.2, 11: 1.2,
                    12: 1.3, 13: 1.2, 14: 1.1, 15: 1.3, 16: 1.4, 17: 1.5,
                    18: 1.4, 19: 1.3, 20: 1.2, 21: 1.1, 22: 0.9, 23: 0.7
                }.get(hour, 1.0)
                
                # Weekend effect
                weekend_factor = 1.2 if day_of_week >= 5 else 1.0
                
                # Seasonal effect
                seasonal_factor = {
                    1: 1.1, 2: 1.0, 3: 0.95, 4: 0.95, 5: 0.9, 6: 0.85,
                    7: 0.9, 8: 0.95, 9: 0.95, 10: 1.0, 11: 1.1, 12: 1.15
                }.get(month, 1.0)
                
                volume = base_demand * hour_factor * weekend_factor * seasonal_factor
                volume += np.random.poisson(2)  # Random variation
                volume = max(int(volume), 0)
                
                call_volumes.append(volume)
                locations.append(np.random.choice(['downtown', 'suburban', 'rural'], p=[0.4, 0.4, 0.2]))
        
        return pd.DataFrame({
            'timestamp': dates,
            'hour': hours,
            'location': locations,
            'call_volume': call_volumes
        })
    
    def generate_paramedic_data(self, n_paramedics=200):
        """Generate paramedic performance data"""
        data = {
            'paramedic_id': np.arange(n_paramedics),
            'years_experience': np.random.uniform(1, 25, n_paramedics),
            'certification_level': np.random.choice(['basic', 'intermediate', 'advanced'], n_paramedics, p=[0.3, 0.4,