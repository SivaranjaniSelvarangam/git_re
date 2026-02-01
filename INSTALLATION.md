"""
INSTALLATION & SETUP GUIDE
Disease Prediction System

Last Updated: January 20, 2026
"""

# ============================================================================
# 📋 PRE-REQUISITES
# ============================================================================

REQUIRED:
1. Python 3.8 or higher
2. MySQL Server (5.7 or higher)
3. pip (Python package installer)
4. Git (optional, for version control)
5. Text editor (VS Code, Sublime Text, etc.)

OPTIONAL (For Email):
1. Gmail account (for SMTP)
2. Basic terminal/PowerShell knowledge

# ============================================================================
# ✅ STEP-BY-STEP INSTALLATION
# ============================================================================

STEP 1: PREPARE ENVIRONMENT (5 minutes)
────────────────────────────────────────

1. Open PowerShell/Terminal/Command Prompt
2. Navigate to project directory:
   
   Windows:
   cd d:\expo2026\human_disease_prediction
   
   macOS/Linux:
   cd ~/expo2026/human_disease_prediction

3. Create Python virtual environment:
   python -m venv venv
   
   Note: This creates isolated Python environment

4. Activate virtual environment:
   
   Windows (PowerShell):
   .\venv\Scripts\Activate.ps1
   
   Windows (CMD):
   venv\Scripts\activate
   
   macOS/Linux:
   source venv/bin/activate
   
   You should see (venv) prefix in terminal

STEP 2: INSTALL DEPENDENCIES (5-10 minutes)
────────────────────────────────────────────

1. Verify virtual environment is active (see (venv) prefix)

2. Install all required packages:
   pip install -r requirements.txt
   
   This will install:
   - Flask and extensions
   - TensorFlow/Keras
   - MySQL connector
   - Email libraries
   - PDF generation tools
   - Data processing libraries

3. Wait for installation to complete
   (May take 5-10 minutes depending on internet speed)

4. Verify installation:
   pip list
   
   You should see all packages listed

STEP 3: SETUP DATABASE (5 minutes)
──────────────────────────────────

Option A: Using MySQL Command Line
────────────────────────────────────

1. Open new terminal/PowerShell

2. Connect to MySQL:
   mysql -u root -p
   (Enter your MySQL root password)

3. Execute database schema:
   SOURCE database/db.sql;
   
   Or:
   mysql -u root -p < database/db.sql

4. Verify database created:
   SHOW DATABASES;
   
   You should see "disease_prediction_db"

5. Exit MySQL:
   EXIT;

Option B: Using MySQL Workbench
────────────────────────────────

1. Open MySQL Workbench

2. Click "File" → "Open SQL Script"

3. Select file: database/db.sql

4. Click "Execute All" or Ctrl+Shift+Enter

5. Verify tables created in left sidebar

STEP 4: CONFIGURE SETTINGS (3 minutes)
──────────────────────────────────────

1. Copy environment template:
   
   Windows:
   copy .env.example .env
   
   macOS/Linux:
   cp .env.example .env

2. Open .env file in text editor

3. Update database credentials if needed:
   DATABASE_URL=mysql+mysqlconnector://root:your_password@localhost:3306/disease_prediction_db

4. Generate new SECRET_KEY:
   python -c "import secrets; print(secrets.token_hex(32))"
   
   Copy output and update SECRET_KEY in .env

5. For email (optional):
   - Generate Gmail App Password
   - Update MAIL_USERNAME and MAIL_PASSWORD in .env

6. Save .env file

STEP 5: TRAIN MACHINE LEARNING MODEL (3-5 minutes)
───────────────────────────────────────────────────

1. Ensure virtual environment is activated

2. Train the model:
   python model/train_model.py
   
   This will:
   - Generate 2000 training samples
   - Build neural network
   - Train for 100 epochs
   - Save model as disease_model.h5
   - Save preprocessor as preprocessor.pkl
   
3. Wait for training to complete
   
   Output should show:
   ✓ Training Complete!
   ✓ Model saved to model/disease_model.h5
   ✓ Preprocessor saved to model/preprocessor.pkl

4. Verify model files created:
   model/disease_model.h5 (should be ~2MB)
   model/preprocessor.pkl (should be ~100KB)

STEP 6: RUN APPLICATION (1 minute)
──────────────────────────────────

1. Ensure virtual environment is activated

2. Start Flask app:
   python app.py
   
   You should see:
   * Running on http://127.0.0.1:5000
   * Debug mode: on

3. Open web browser

4. Navigate to:
   http://localhost:5000
   
   The login page should appear

STEP 7: TEST APPLICATION (5 minutes)
────────────────────────────────────

1. Register new account:
   - Click "Register here" link
   - Fill in form with test data:
     * First Name: John
     * Last Name: Doe
     * Username: johndoe
     * Email: john@example.com
     * Password: TestPass123!
   - Click "Create Account"

2. Login:
   - Enter email and password
   - Click "Login"

3. Make prediction:
   - Click "New Prediction"
   - Fill in sample health data
   - Click "Get Prediction"

4. View results:
   - See disease prediction
   - Download PDF report
   - Check email for notification

# ============================================================================
# 🐛 TROUBLESHOOTING
# ============================================================================

PROBLEM: "Python not found" or "python: command not found"
SOLUTION:
  1. Python might not be in PATH
  2. Try: python3 --version
  3. If both fail, reinstall Python
  4. During installation, check "Add Python to PATH"

PROBLEM: "Module not found" error (Flask, TensorFlow, etc.)
SOLUTION:
  1. Verify virtual environment is activated
  2. Run: pip install -r requirements.txt
  3. Wait for complete installation
  4. Run: pip list (to verify)

PROBLEM: "MySQL connection refused"
SOLUTION:
  1. Verify MySQL is running:
     Windows: Services (mysql80)
     macOS: System Preferences → MySQL
     Linux: sudo systemctl status mysql
  2. Check credentials in .env file
  3. Test connection: mysql -u root -p
  4. If port is wrong, update DATABASE_URL

PROBLEM: "Error: Database does not exist"
SOLUTION:
  1. Run database setup again:
     mysql -u root -p < database/db.sql
  2. Verify: mysql -u root -p -e "SHOW DATABASES;"
  3. Should show disease_prediction_db

PROBLEM: "Model not found" or "disease_model.h5 not found"
SOLUTION:
  1. Train model: python model/train_model.py
  2. Wait for training to complete
  3. Verify files in model/ folder
  4. Restart Flask app

PROBLEM: "Email not sending"
SOLUTION:
  1. For Gmail:
     - Enable 2-Factor Authentication
     - Generate App Password (not regular password)
     - Update MAIL_PASSWORD in .env
  2. Test SMTP settings:
     - Verify MAIL_SERVER: smtp.gmail.com
     - Verify MAIL_PORT: 587
     - Verify MAIL_USE_TLS: True
  3. Check firewall/antivirus blocking port 587

PROBLEM: "Port 5000 already in use"
SOLUTION:
  1. Find process using port:
     Windows: netstat -ano | findstr :5000
     Linux/Mac: lsof -i :5000
  2. Kill the process or use different port:
     python app.py --port 5001

PROBLEM: "AttributeError: app.config" or similar errors
SOLUTION:
  1. Delete __pycache__ folders:
     find . -type d -name __pycache__ -exec rm -r {} +
  2. Restart Flask app
  3. Clear browser cache

PROBLEM: "Cannot find requirements.txt"
SOLUTION:
  1. Verify you're in correct directory:
     dir (Windows) or ls (Linux/Mac)
  2. Should see requirements.txt in current directory
  3. If missing, download from project folder

# ============================================================================
# 🚀 RUNNING THE APPLICATION
# ============================================================================

DAILY STARTUP:
──────────────

1. Open terminal/PowerShell

2. Navigate to project:
   cd path/to/human_disease_prediction

3. Activate virtual environment:
   Windows: venv\Scripts\activate
   Linux/Mac: source venv/bin/activate

4. Start Flask:
   python app.py

5. Open browser:
   http://localhost:5000

6. Use application as normal

SHUTTING DOWN:
──────────────

1. Press Ctrl+C in terminal running Flask

2. Deactivate virtual environment (optional):
   deactivate

3. Close terminal

# ============================================================================
# 📊 USEFUL COMMANDS
# ============================================================================

View installed packages:
  pip list

Update specific package:
  pip install --upgrade flask

Check Python version:
  python --version

Access Flask shell:
  flask shell
  >>> from database.models import User
  >>> User.query.all()
  >>> exit()

View Flask app logs:
  python app.py (with output)

Reinstall dependencies:
  pip install -r requirements.txt --force-reinstall

Reset virtual environment:
  rm -r venv (then recreate)

# ============================================================================
# 🔒 SECURITY SETUP
# ============================================================================

BEFORE DEPLOYMENT:

1. Change SECRET_KEY:
   - Generate new key: python -c "import secrets; print(secrets.token_hex(32))"
   - Update in config.py or .env

2. Update database password:
   - Change MySQL root password
   - Update DATABASE_URL

3. Configure email properly:
   - Use production SMTP service
   - Enable SSL/TLS
   - Use app-specific passwords

4. Enable HTTPS:
   - Get SSL certificate
   - Configure Flask for HTTPS
   - Update config.py

5. Set production environment:
   - FLASK_ENV=production
   - DEBUG=False

# ============================================================================
# 📱 ACCESSING FROM OTHER DEVICES
# ============================================================================

Same Network:
──────────────

1. Find your computer's IP:
   Windows: ipconfig (look for IPv4 Address)
   Linux/Mac: ifconfig (look for inet)

2. Start Flask with:
   python app.py --host 0.0.0.0

3. Access from other device:
   http://your-ip:5000

External Access:
─────────────────

1. Configure port forwarding on router
2. Use dynamic DNS service
3. Deploy to cloud (Heroku, AWS, etc.)

# ============================================================================
# ✨ NEXT STEPS AFTER INSTALLATION
# ============================================================================

1. ✓ Explore application features
2. ✓ Create test predictions
3. ✓ Test PDF generation
4. ✓ Configure email notifications
5. ✓ Review code and architecture
6. ✓ Customize diseases if needed
7. ✓ Plan deployment strategy
8. ✓ Setup production environment

# ============================================================================
# 📚 ADDITIONAL RESOURCES
# ============================================================================

Documentation:
  - README.md (Complete documentation)
  - QUICKSTART.md (Quick setup guide)
  - PROJECT_SUMMARY.txt (Feature overview)

Official Documentation:
  - Flask: https://flask.palletsprojects.com/
  - TensorFlow: https://tensorflow.org/
  - MySQL: https://dev.mysql.com/doc/
  - SQLAlchemy: https://docs.sqlalchemy.org/

# ============================================================================
# ✅ INSTALLATION CHECKLIST
# ============================================================================

[ ] Python 3.8+ installed
[ ] MySQL Server running
[ ] Virtual environment created
[ ] Virtual environment activated
[ ] Dependencies installed (pip install -r requirements.txt)
[ ] Database created (database/db.sql executed)
[ ] Configuration file (.env) created
[ ] Environment variables configured
[ ] Model trained (python model/train_model.py)
[ ] Flask app starts (python app.py)
[ ] Login page loads (http://localhost:5000)
[ ] Can register account
[ ] Can login
[ ] Can make prediction
[ ] Can view results
[ ] Can download PDF (if configured)

If all checked, installation is complete! 🎉

# ============================================================================
# 📞 SUPPORT CHECKLIST
# ============================================================================

If something doesn't work:

1. [ ] Read error message carefully
2. [ ] Check Troubleshooting section
3. [ ] Review requirements.txt (all installed?)
4. [ ] Verify database is running
5. [ ] Check .env configuration
6. [ ] Review Flask debug output
7. [ ] Check browser console (F12)
8. [ ] Try restarting Flask app
9. [ ] Try restarting virtual environment
10. [ ] Check internet connection (for downloads)

# ============================================================================

Installation Complete! You're ready to use the Disease Prediction System.

For questions or issues, refer to README.md or PROJECT_SUMMARY.txt

Happy Predicting! 🏥✨
"""

print(__doc__)
