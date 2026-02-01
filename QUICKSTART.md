"""
QUICK START GUIDE - Disease Prediction System
Complete walkthrough to get the application running in 10 minutes
"""

# ============================================================================
# STEP 1: INSTALLATION (5 minutes)
# ============================================================================

# 1.1 Extract the project to your desired location
# Already done - project is in: d:\expo2026\human_disease_prediction

# 1.2 Open PowerShell/Terminal in the project directory
# cd d:\expo2026\human_disease_prediction

# 1.3 Create Python virtual environment
python -m venv venv

# 1.4 Activate virtual environment
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate

# 1.5 Install dependencies
pip install -r requirements.txt
# Wait for installation to complete (5-10 minutes)

# ============================================================================
# STEP 2: DATABASE SETUP (2 minutes)
# ============================================================================

# 2.1 Open MySQL Command Line or MySQL Workbench
# Ensure MySQL is running on your system

# 2.2 Create database and tables
# Option A: Using MySQL Command Line
mysql -u root -p < database/db.sql
# Enter your MySQL root password

# Option B: Using MySQL Workbench
# 1. Open MySQL Workbench
# 2. Click "File" > "Open SQL Script"
# 3. Select database/db.sql
# 4. Execute the script

# Verify database was created:
mysql -u root -p
mysql> SHOW DATABASES;
mysql> USE disease_prediction_db;
mysql> SHOW TABLES;
mysql> EXIT;

# ============================================================================
# STEP 3: CONFIGURATION (2 minutes)
# ============================================================================

# 3.1 Copy environment template
# Windows:
copy .env.example .env

# macOS/Linux:
cp .env.example .env

# 3.2 Edit .env file with your settings
# Open .env in your text editor and update:

# Option 1: Using default MySQL (no change needed if MySQL is local)
# DATABASE_URL=mysql+mysqlconnector://root:password@localhost:3306/disease_prediction_db

# Option 2: For Gmail email notifications
# MAIL_USERNAME=your-email@gmail.com
# MAIL_PASSWORD=your-16-character-app-password
# (Generate at: https://myaccount.google.com/apppasswords)

# 3.3 Generate secret key
python -c "import secrets; print('SECRET_KEY=' + secrets.token_hex(32))"
# Copy the output and paste into .env file as SECRET_KEY value

# ============================================================================
# STEP 4: TRAIN MODEL (3 minutes)
# ============================================================================

# 4.1 Train the disease prediction model
# This creates disease_model.h5 and preprocessor.pkl
python model/train_model.py

# Wait for training to complete
# You should see:
# ✓ Model and preprocessor loaded successfully
# Training Complete!

# ============================================================================
# STEP 5: RUN APPLICATION (1 minute)
# ============================================================================

# 5.1 Start the Flask application
python app.py

# You should see output like:
# * Running on http://127.0.0.1:5000
# * Debug mode: on

# ============================================================================
# STEP 6: TEST THE APPLICATION
# ============================================================================

# 6.1 Open web browser
# Navigate to: http://localhost:5000

# 6.2 Register a new account
# Click "Register here"
# Fill in:
#   - First Name: John
#   - Last Name: Doe
#   - Username: johndoe
#   - Email: john@example.com
#   - Password: SecurePass123!
#   - Confirm Password: SecurePass123!
# Click "Create Account"

# 6.3 Login
# Enter your email and password
# Click "Login"

# 6.4 Make a prediction
# Click "New Prediction"
# Fill in sample health data:
#   - Age: 35
#   - Gender: Male
#   - Weight: 75
#   - Height: 175
#   - Blood Pressure: 120/80
#   - Heart Rate: 72
#   - Temperature: 36.5
#   - Oxygen Level: 98
#   - Physical Activity: Moderate
#   - Symptoms: Check "Cough" and "Fatigue"
# Click "Get Prediction"

# 6.5 View results
# See the prediction and risk assessment
# Download PDF report
# Check your email for results

# ============================================================================
# TROUBLESHOOTING
# ============================================================================

# Problem: "ModuleNotFoundError" or "ImportError"
# Solution: pip install --upgrade pip
#          pip install -r requirements.txt

# Problem: Database connection error
# Solution: Check MySQL is running
#          Verify credentials in .env file
#          Run: mysql -u root -p (test connection)

# Problem: Model not found error
# Solution: Run: python model/train_model.py
#          Check disease_model.h5 exists in model/ folder

# Problem: Email not sending
# Solution: For Gmail:
#          1. Enable 2-Factor Authentication in Google Account
#          2. Generate App Password at myaccount.google.com/apppasswords
#          3. Update .env with the 16-character password
#          4. Restart Flask app

# Problem: Port 5000 already in use
# Solution: python app.py --port 5001
#          Or: netstat -ano | findstr :5000 (find what's using it)

# ============================================================================
# USEFUL COMMANDS
# ============================================================================

# View application logs:
# Open another terminal with venv activated, run: tail -f app.log

# Access Flask shell (for debugging):
flask shell
>>> from database.models import User, Prediction
>>> User.query.all()  # List all users
>>> exit()

# Stop the application:
# Press Ctrl+C in the terminal

# Deactivate virtual environment:
deactivate

# Reset database (WARNING: deletes all data):
# 1. mysql -u root -p
# 2. DROP DATABASE disease_prediction_db;
# 3. Then re-run database/db.sql

# Retrain the model:
python model/train_model.py

# ============================================================================
# FILE DESCRIPTIONS
# ============================================================================

app.py                  - Main Flask application with all routes
config.py              - Configuration settings and constants
requirements.txt       - Python package dependencies
setup.py              - Automated setup script

database/
  db.sql              - Database schema and tables
  models.py           - SQLAlchemy database models

model/
  train_model.py      - Deep learning model training script
  preprocess.py       - Data preprocessing utilities
  disease_model.h5    - Trained neural network model (generated)
  preprocessor.pkl    - Data preprocessor (generated)

templates/
  login.html          - Login page
  register.html       - User registration page
  dashboard.html      - Main dashboard
  predict.html        - Health data form
  result.html         - Prediction results page

static/
  css/style.css       - Main stylesheet
  js/script.js        - Client-side JavaScript

utils/
  auth.py             - Authentication utilities
  email_service.py    - Email sending functionality
  pdf_report.py       - PDF report generation

# ============================================================================
# FEATURES OVERVIEW
# ============================================================================

1. AUTHENTICATION
   - User registration with email validation
   - Secure login with password hashing
   - Session management with timeout
   - Role-based access control

2. HEALTH ASSESSMENT
   - Comprehensive health data collection form
   - Real-time form validation
   - Health metrics storage

3. AI PREDICTION
   - Deep Neural Network using TensorFlow
   - 9 disease classification
   - Confidence scoring (0-100%)
   - Risk level assessment

4. EMAIL NOTIFICATIONS
   - Automatic delivery of prediction results
   - HTML-formatted emails
   - Email tracking and logging

5. PDF REPORTS
   - Professional medical report generation
   - Patient information summary
   - Prediction results with visualizations
   - Download capability

6. DASHBOARD
   - Prediction history
   - Statistics and analytics
   - Quick actions

# ============================================================================
# NEXT STEPS
# ============================================================================

1. Explore the application features
2. Create multiple test predictions
3. Test email delivery (if configured)
4. Download PDF reports
5. Review the code to understand architecture
6. Customize diseases or health metrics as needed
7. Deploy to production (see README.md)

# ============================================================================
# SECURITY REMINDERS
# ============================================================================

1. Change SECRET_KEY in production
2. Use strong database passwords
3. Enable HTTPS in production
4. Use environment variables for credentials
5. Regularly backup your database
6. Review audit logs periodically
7. Keep dependencies updated
8. Follow GDPR/privacy regulations for healthcare data

# ============================================================================
# SUPPORT
# ============================================================================

For issues or more information:
1. Read README.md for detailed documentation
2. Check troubleshooting section above
3. Review code comments for implementation details
4. Check database schema in database/db.sql
5. Review Flask documentation: https://flask.palletsprojects.com/

Happy Predicting! 🏥

Generated: January 2026
System: Human Disease Prediction v1.0
"""

# To run this, save as QUICKSTART.md or read the above in your terminal
print(__doc__)
