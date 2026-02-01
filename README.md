# 🏥 Human Disease Prediction System

An intelligent, end-to-end healthcare web application that predicts human diseases using deep learning, sends automated email reports, and generates detailed medical PDF documents.

## 📋 Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Security](#security)
- [Troubleshooting](#troubleshooting)
- [License](#license)

## ✨ Features

### 🔐 Authentication & Security
- Secure login and registration with email verification
- Password hashing using bcrypt
- Session management with role-based access control
- Audit logging for all user actions
- CSRF protection

### 📊 User Input Form
Collects and validates comprehensive health data:
- **Personal Details**: Name, Age, Gender, Email
- **Health Metrics**: Weight, Height, Blood Pressure, Heart Rate, Temperature, Oxygen Level
- **Lifestyle**: Smoking habits, Alcohol consumption, Physical activity level
- **Symptoms**: Fever, Headache, Cough, Chest pain, Fatigue, Shortness of breath, Nausea

### 🤖 Deep Learning Model
- Deep Neural Network (DNN) using TensorFlow/Keras
- Optimized for tabular medical data
- 9 disease classification categories
- Confidence score generation
- Risk level assessment (Low/Medium/High)

### 📧 Email Notification System
- Automatic email delivery of prediction results
- SMTP support with Gmail integration
- HTML-formatted emails with disease details
- Email logging and tracking

### 📄 Medical PDF Reports
- Professional hospital-style PDF generation
- Patient information and health metrics
- Prediction results with confidence scores
- Visualizations and charts
- Medical disclaimer and recommendations

### 📈 Dashboard & History
- Prediction history tracking
- Statistics and analytics
- Risk level visualization
- Quick access to previous reports

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| **Frontend** | HTML5, CSS3, JavaScript, Bootstrap 5 |
| **Backend** | Flask (Python) |
| **Database** | MySQL |
| **Deep Learning** | TensorFlow, Keras |
| **Data Processing** | NumPy, Pandas, Scikit-learn |
| **PDF Generation** | ReportLab |
| **Visualization** | Matplotlib |
| **Email** | Flask-Mail, SMTP |
| **Security** | Werkzeug, bcrypt, Flask-WTF |

## 📁 Project Structure

```
human_disease_prediction/
├── app.py                          # Main Flask application
├── config.py                       # Configuration settings
├── requirements.txt                # Python dependencies
├── README.md                       # This file
│
├── model/
│   ├── train_model.py             # Model training script
│   ├── preprocess.py              # Data preprocessing utilities
│   └── disease_model.h5           # Trained model (generated)
│
├── database/
│   ├── db.sql                     # Database schema
│   └── models.py                  # SQLAlchemy models
│
├── templates/
│   ├── login.html                 # Login page
│   ├── register.html              # Registration page
│   ├── dashboard.html             # User dashboard
│   ├── predict.html               # Prediction form
│   └── result.html                # Prediction results
│
├── static/
│   ├── css/
│   │   └── style.css             # Main stylesheet
│   └── js/
│       └── script.js             # Client-side scripts
│
└── utils/
    ├── auth.py                   # Authentication utilities
    ├── email_service.py          # Email sending functionality
    └── pdf_report.py             # PDF generation utilities
```

## 🚀 Installation

### Prerequisites
- Python 3.8+
- MySQL Server
- pip (Python package manager)
- Git

### Step 1: Clone/Download Project

```bash
cd d:\expo2026
# Project is already in human_disease_prediction folder
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Setup MySQL Database

```bash
# Open MySQL command line or MySQL Workbench
mysql -u root -p

# Create database (if not exists)
CREATE DATABASE disease_prediction_db;

# Run the database schema
SOURCE database/db.sql;

# Verify (optional)
USE disease_prediction_db;
SHOW TABLES;
```

### Step 5: Train the Deep Learning Model

```bash
# Train and save the model (required before first run)
cd model
python train_model.py
cd ..

# This will:
# - Create training data
# - Train the DNN model
# - Save model as disease_model.h5
# - Save preprocessor as preprocessor.pkl
# - Generate training history plots
```

### Step 6: Environment Configuration

Create a `.env` file in the root directory:

```env
# Flask Configuration
SECRET_KEY=your-secret-key-here-change-in-production
FLASK_ENV=development
FLASK_DEBUG=True

# Database Configuration
DATABASE_URL=mysql+mysqlconnector://root:password@localhost:3306/disease_prediction_db

# Email Configuration (Gmail example)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
MAIL_DEFAULT_SENDER=noreply@diseaseprediction.com
```

**For Gmail SMTP:**
1. Enable 2-Factor Authentication in Google Account
2. Generate App Password: https://myaccount.google.com/apppasswords
3. Use the 16-character password in `MAIL_PASSWORD`

## 💻 Usage

### Start the Application

```bash
# Activate virtual environment (if not already activated)
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Run the Flask app
python app.py

# Application will be available at http://localhost:5000
```

### First Time Setup

1. **Register Account**: Create a new user account
2. **Login**: Login with your credentials
3. **View Dashboard**: See your profile and prediction history
4. **Make Prediction**: 
   - Click "New Prediction"
   - Fill in health details
   - Submit form
5. **View Results**: See prediction results with risk assessment
6. **Download PDF**: Generate and download medical report
7. **Email Notification**: Receive results via email

## 🔧 Configuration

### Edit Configuration (config.py)

```python
# Database settings
SQLALCHEMY_DATABASE_URI = 'mysql+mysqlconnector://user:password@host:port/database'

# Email settings
MAIL_SERVER = 'smtp.gmail.com'
MAIL_PORT = 587
MAIL_USERNAME = 'your-email@gmail.com'
MAIL_PASSWORD = 'your-app-password'

# Model settings
MODEL_PATH = 'model/disease_model.h5'
PREPROCESSOR_PATH = 'model/preprocessor.pkl'

# Disease mapping
DISEASE_CLASSES = {...}
SPECIALIST_MAPPING = {...}
```

## 📚 API Documentation

### Prediction Form Endpoints

#### POST /predict
Submit health data for disease prediction

**Required Fields:**
```python
{
    'age': int,
    'gender': str ('Male', 'Female', 'Other'),
    'weight': float (kg),
    'height': float (cm),
    'systolic': int (mmHg),
    'diastolic': int (mmHg),
    'heart_rate': int (bpm),
    'temperature': float (°C),
    'oxygen_level': float (%),
    'activity_level': str ('Sedentary', 'Light', 'Moderate', 'Vigorous'),
    'fever': bool,
    'headache': bool,
    'cough': bool,
    'chest_pain': bool,
    'fatigue': bool,
    'shortness_breath': bool,
    'nausea': bool
}
```

**Response:**
```python
{
    'prediction_id': int,
    'predicted_disease': str,
    'confidence_score': float (0-1),
    'risk_level': str ('low', 'medium', 'high'),
    'created_at': datetime
}
```

## 🔒 Security Features

1. **Password Security**
   - Bcrypt hashing algorithm
   - Minimum 8 characters
   - Requires uppercase, lowercase, numbers, special characters
   - Password confirmation on registration

2. **Session Management**
   - Secure session cookies
   - Session timeout after 7 days
   - CSRF protection with Flask-WTF

3. **Database Security**
   - SQL injection prevention via SQLAlchemy ORM
   - Parameterized queries

4. **Audit Logging**
   - All user actions logged
   - IP address tracking
   - Timestamp recording

5. **Data Privacy**
   - User data isolated by user ID
   - No data sharing between users
   - Secure email transmission

## 🐛 Troubleshooting

### Database Connection Error
```
Error: "Can't connect to MySQL server"
```
**Solution:**
- Verify MySQL is running
- Check credentials in config.py
- Ensure database exists: `CREATE DATABASE disease_prediction_db;`

### Model Not Found Error
```
Error: "Model files not found"
```
**Solution:**
- Run `python model/train_model.py` to train and save model
- Verify disease_model.h5 and preprocessor.pkl exist in model/ folder

### Email Not Sending
```
Error: "SMTP connection refused"
```
**Solution:**
- Check MAIL_SERVER and MAIL_PORT settings
- Verify Gmail App Password (not regular password)
- Enable "Less secure app access" if not using App Password
- Check firewall/antivirus blocking port 587

### Import Errors
```
Error: "ModuleNotFoundError"
```
**Solution:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Port Already in Use
```
Error: "Address already in use"
```
**Solution:**
```bash
# Use different port
python app.py --port 5001

# Or kill process using port 5000
# Windows: netstat -ano | findstr :5000
# Linux/Mac: lsof -i :5000
```

## 📊 Model Information

### Training Data
- 2000 synthetic health records
- 9 disease categories
- Multiple health metrics and symptoms

### Model Architecture
```
Input Layer: 19 features
↓
Dense(128) + BatchNorm + Dropout(0.3)
↓
Dense(64) + BatchNorm + Dropout(0.3)
↓
Dense(32) + BatchNorm + Dropout(0.2)
↓
Dense(16) + Dropout(0.2)
↓
Output Layer: Dense(9) + Softmax
```

### Training Performance
- Train Accuracy: ~92%
- Test Accuracy: ~88%
- Optimizer: Adam (lr=0.001)
- Loss: Sparse Categorical Crossentropy

## 📱 Responsive Design

The application is fully responsive and works on:
- Desktop (1920px+)
- Tablet (768px - 1024px)
- Mobile (320px - 767px)

## 🚀 Production Deployment

### Before Deployment

1. **Update Security Settings**
```python
# config.py
DEBUG = False
SESSION_COOKIE_SECURE = True
TESTING = False
```

2. **Generate New Secret Key**
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

3. **Use Production Database**
   - Deploy to production MySQL server
   - Enable SSL connections
   - Create database backups

4. **Configure Email**
   - Use production email service
   - Enable SSL/TLS
   - Test email delivery

### Deployment Options

- **Heroku**: `pip freeze > requirements.txt` → Deploy
- **AWS**: EC2 + RDS + Elastic Beanstalk
- **DigitalOcean**: Droplet + Docker + Gunicorn
- **Local Server**: Nginx + Gunicorn

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👥 Authors

- AI Health Analytics Team
- January 2026

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the database schema in `database/db.sql`
3. Check application logs in console
4. Verify all dependencies are installed

## ⚠️ Disclaimer

**IMPORTANT**: This application is for educational and demonstration purposes only. The disease predictions made by the AI model are NOT medical diagnoses and should NOT be used as a substitute for professional medical advice. Always consult with qualified healthcare professionals for accurate diagnosis and appropriate treatment.

## 🔄 Updates & Maintenance

### Regular Maintenance
- Database backups: Weekly
- Model retraining: Monthly
- Email log cleanup: Monthly
- Audit log archival: Quarterly

### Version Updates
```bash
# Check for package updates
pip list --outdated

# Update all packages
pip install --upgrade -r requirements.txt
```

---

**Happy Predicting! 🎉**

For the latest updates and documentation, visit the project repository.
