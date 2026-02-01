"""
Configuration file for the Human Disease Prediction Application
Contains database, email, and app settings
"""
import os
from datetime import timedelta

class Config:
    """Base configuration class"""
    
    # Flask Settings
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')
    DEBUG = False
    TESTING = False
    
    # Session Configuration
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)
    SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    # Database Configuration
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL',
        'mysql+mysqlconnector://root:password@localhost:3306/disease_prediction_db'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Email Configuration (Gmail SMTP)
    MAIL_SERVER = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
    MAIL_PORT = int(os.getenv('MAIL_PORT', 587))
    MAIL_USE_TLS = os.getenv('MAIL_USE_TLS', True)
    MAIL_USERNAME = os.getenv('MAIL_USERNAME', 'your-email@gmail.com')
    MAIL_PASSWORD = os.getenv('MAIL_PASSWORD', 'your-app-password')
    MAIL_DEFAULT_SENDER = os.getenv('MAIL_DEFAULT_SENDER', 'noreply@diseaseprediction.com')
    
    # Model Configuration
    MODEL_PATH = 'model/disease_model.h5'
    PREPROCESSOR_PATH = 'model/preprocessor.pkl'
    
    # Upload Configuration
    UPLOAD_FOLDER = 'static/uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'pdf', 'txt'}
    
    # Disease Mapping
    DISEASE_CLASSES = {
        0: 'Common Cold',
        1: 'Influenza (Flu)',
        2: 'COVID-19',
        3: 'Pneumonia',
        4: 'Tuberculosis',
        5: 'Asthma',
        6: 'Allergies',
        7: 'Healthy',
        8: 'Bronchitis'
    }
    
    # Disease to Specialist Mapping
    SPECIALIST_MAPPING = {
        'Common Cold': 'General Practitioner / Physician',
        'Influenza (Flu)': 'Infectious Disease Specialist / GP',
        'COVID-19': 'Infectious Disease Specialist / Pulmonologist',
        'Pneumonia': 'Pulmonologist / Infectious Disease Specialist',
        'Tuberculosis': 'Pulmonologist / TB Specialist',
        'Asthma': 'Pulmonologist / Allergist',
        'Allergies': 'Allergist / Dermatologist',
        'Healthy': 'No Specialist Needed',
        'Bronchitis': 'Pulmonologist / GP'
    }
    
    # Risk Level Configuration
    RISK_LEVELS = {
        'low': (0.0, 0.4),
        'medium': (0.4, 0.7),
        'high': (0.7, 1.0)
    }


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    SESSION_COOKIE_SECURE = True


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
