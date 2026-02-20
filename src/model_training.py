"""
AeroSense: Air Quality Intelligence System
Model Training Module - Advanced ML model training with ensemble methods
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.
metrics import precision_recall_fscore_support
import joblib
import json
import os
from data_preprocessing import AirQualityPreprocessor

class AirQualityModel:
    """
    Advanced ML model for air quality prediction
    Uses ensemble methods for robust classification
    """
    
    def __init__(self, model_type='random_forest'):
        self.model_type = model_type
        self.model = None
        self.preprocessor = AirQualityPreprocessor()
        self.metrics = {}
        
    def build_model(self):
        """Build machine learning model"""
        
        if self.model_type == 'random_forest':
            # Random Forest with optimized hyperparameters
            self.model = RandomForestClassifier(
                n_estimators=100,
                max_depth=15,
                min_samples_split=5,
                min_samples_leaf=2,
                max_features='sqrt',
                random_state=42,
                n_jobs=-1
            )
        elif self.model_type == 'gradient_boosting':
            # Gradient Boosting for better accuracy
            self.model = GradientBoostingClassifier(
                n_estimators=100,
                learning_rate=0.1,
                max_depth=5,
                random_state=42
            )
        
        print(f"✓ Model initialized: {self.model_type}")
        return self.model
    
    def train(self, X_train, y_train, X_val=None, y_val=None):
        """Train the model"""
        
        print("\nTraining model...")
        self.model.fit(X_train, y_train)
        
        # Training metrics
        train_pred = self.model.predict(X_train)
        train_accuracy = accuracy_score(y_train, train_pred)
        print(f"Training Accuracy: {train_accuracy:.4f}")
        
        # Validation metrics
        if X_val is not None and y_val is not None:
            val_pred = self.model.predict(X_val)
            val_accuracy = accuracy_score(y_val, val_pred)
            print(f"Validation Accuracy: {val_accuracy:.4f}")
            
            self.metrics['validation_accuracy'] = val_accuracy
        
        self.metrics['training_accuracy'] = train_accuracy
        
        # Cross-validation score
        cv_scores = cross_val_score(self.model, X_train, y_train, cv=5)
        print(f"Cross-Validation Score: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")
        
        self.metrics['cv_mean'] = cv_scores.mean()
        self.metrics['cv_std'] = cv_scores.std()
        
        return self.model
    
    def evaluate(self, X_test, y_test):
        """Comprehensive model evaluation"""
        
        y_pred = self.model.predict(X_test)
        
        # Accuracy
        accuracy = accuracy_score(y_test, y_pred)
        print(f"\nTest Accuracy: {accuracy:.4f}")
        
        # Classification report
        target_names = self.preprocessor.label_encoder.classes_
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred, target_names=target_names))
        
        # Confusion matrix
        cm = confusion_matrix(y_test, y_pred)
        print("\nConfusion Matrix:")
        print(cm)
        
        # Precision, Recall, F1-score
        precision, recall, f1, support = precision_recall_fscore_support(
            y_test, y_pred, average='weighted'
        )
        
        self.metrics.update({
            'test_accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
            'confusion_matrix': cm.tolist()
        })
        
        return self.metrics
    
    def feature_importance(self):
        """Analyze feature importance"""
        
        if hasattr(self.model, 'feature_importances_'):
            importance_df = pd.DataFrame({
                'feature': self.preprocessor.feature_columns,
                'importance': self.model.feature_importances_
            }).sort_values('importance', ascending=False)
            
            print("\nTop 10 Important Features:")
            print(importance_df.head(10))
            
            self.metrics['feature_importance'] = importance_df.to_dict('records')
            
            return importance_df
        else:
            print("Feature importance not available for this model")
            return None
    
    def hyperparameter_tuning(self, X_train, y_train):
        """Perform hyperparameter tuning using GridSearch"""
        
        print("\nPerforming hyperparameter tuning...")
        
        if self.model_type == 'random_forest':
            param_grid = {
                'n_estimators': [50, 100, 150],
                'max_depth': [10, 15, 20],
                'min_samples_split': [2, 5, 10]
            }
        elif self.model_type == 'gradient_boosting':
            param_grid = {
                'n_estimators': [50, 100, 150],
                'learning_rate': [0.01, 0.1, 0.2],
                'max_depth': [3, 5, 7]
            }
        
        grid_search = GridSearchCV(
            self.model, param_grid, cv=3, 
            scoring='accuracy', n_jobs=-1, verbose=1
        )
        
        grid_search.fit(X_train, y_train)
        
        print(f"\nBest parameters: {grid_search.best_params_}")
        print(f"Best cross-validation score: {grid_search.best_score_:.4f}")
        
        self.model = grid_search.best_estimator_
        self.metrics['best_params'] = grid_search.best_params_
        self.metrics['best_cv_score'] = grid_search.best_score_
        
        return self.model
    
    def save_model(self, model_path='models/trained_model.pkl',
                   metrics_path='models/model_metrics.json'):
        """Save trained model and metrics"""
        
        os.makedirs(os.path.dirname(model_path), exist_ok=True)
        
        joblib.dump(self.model, model_path)
        
        with open(metrics_path, 'w') as f:
            json.dump(self.metrics, f, indent=4)
        
        print(f"\n✓ Model saved to {model_path}")
        print(f"✓ Metrics saved to {metrics_path}")
    
    def load_model(self, model_path='models/trained_model.pkl'):
        """Load trained model"""
        self.model = joblib.load(model_path)
        print("✓ Model loaded successfully")
        return self.model
    
    def full_training_pipeline(self, data_path='data/sample_datasets/training_data.csv',
                              tune_hyperparameters=False):
        """Complete training pipeline"""
        
        print("="*60)
        print("AeroSense Model Training Pipeline")
        print("="*60)
        
        # Load and preprocess data
        X, y, df = self.preprocessor.process_pipeline(data_path, fit=True)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        X_train, X_val, y_train, y_val = train_test_split(
            X_train, y_train, test_size=0.2, random_state=42, stratify=y_train
        )
        
        print(f"\nData split:")
        print(f"Training: {len(X_train)}, Validation: {len(X_val)}, Test: {len(X_test)}")
        
        # Build model
        self.build_model()
        
        # Hyperparameter tuning (optional)
        if tune_hyperparameters:
            self.hyperparameter_tuning(X_train, y_train)
        
        # Train model
        self.train(X_train, y_train, X_val, y_val)
        
        # Evaluate
        self.evaluate(X_test, y_test)
        
        # Feature importance
        self.feature_importance()
        
        # Save everything
        self.save_model()
        self.preprocessor.save_preprocessor()
        
        print("\n" + "="*60)
        print("Training Complete!")
        print("="*60)
        
        return self.model, self.metrics

# Run training if executed directly
if __name__ == "__main__":
    model = AirQualityModel(model_type='random_forest')
    trained_model, metrics = model.full_training_pipeline(
        tune_hyperparameters=False  # Set to True for better accuracy (takes longer)
    )