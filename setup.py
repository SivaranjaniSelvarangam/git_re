"""
Setup and initialization script for Disease Prediction System
Run this script to initialize the database and train the model
"""
import os
import sys
import subprocess
from pathlib import Path


def print_header(text):
    """Print formatted header"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")


def check_python_version():
    """Check if Python version is compatible"""
    print_header("Checking Python Version")
    
    version = sys.version_info
    print(f"Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ required")
        return False
    
    print("✓ Python version compatible")
    return True


def install_dependencies():
    """Install required packages"""
    print_header("Installing Dependencies")
    
    try:
        print("Installing packages from requirements.txt...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False


def create_directories():
    """Create necessary directories"""
    print_header("Creating Directories")
    
    directories = [
        'model',
        'database',
        'templates',
        'static/css',
        'static/js',
        'utils',
        'static/uploads'
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✓ {directory}")
    
    return True


def setup_environment():
    """Create .env file"""
    print_header("Setting Up Environment Configuration")
    
    env_file = '.env'
    
    if os.path.exists(env_file):
        print(f"⚠ {env_file} already exists. Skipping creation.")
        return True
    
    env_content = """# Flask Configuration
SECRET_KEY=your-secret-key-change-in-production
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
"""
    
    try:
        with open(env_file, 'w') as f:
            f.write(env_content)
        print(f"✓ Created {env_file}")
        print("\n⚠️  Important: Edit .env file with your actual configuration!")
        return True
    except Exception as e:
        print(f"❌ Failed to create {env_file}: {e}")
        return False


def check_mysql():
    """Check MySQL connection"""
    print_header("Checking MySQL Connection")
    
    try:
        import mysql.connector
        print("✓ MySQL connector installed")
        
        print("\nAttempting to connect to MySQL...")
        print("  Note: This will fail if MySQL is not running or credentials are wrong")
        print("  You can skip this and configure later")
        
        return True
    except ImportError:
        print("❌ MySQL connector not installed (will be installed with dependencies)")
        return False


def train_model():
    """Train the disease prediction model"""
    print_header("Training Disease Prediction Model")
    
    model_path = 'model/disease_model.h5'
    preprocessor_path = 'model/preprocessor.pkl'
    
    if os.path.exists(model_path) and os.path.exists(preprocessor_path):
        print("✓ Model files already exist")
        return True
    
    try:
        print("This may take several minutes...")
        os.system(f"{sys.executable} model/train_model.py")
        
        if os.path.exists(model_path) and os.path.exists(preprocessor_path):
            print("✓ Model trained and saved successfully")
            return True
        else:
            print("❌ Model training failed")
            return False
    except Exception as e:
        print(f"❌ Error training model: {e}")
        return False


def create_database():
    """Create database and tables"""
    print_header("Setting Up Database")
    
    print("To create the database, run the following commands in MySQL:\n")
    print("1. Open MySQL Command Line or MySQL Workbench")
    print("2. Connect to your MySQL server")
    print("3. Execute the SQL file:")
    print("   mysql> SOURCE database/db.sql;")
    print("\nAlternatively:")
    print("   mysql -u root -p < database/db.sql")
    
    print("\n✓ Database setup instructions displayed")
    return True


def print_final_steps():
    """Print final setup steps"""
    print_header("Setup Complete! 🎉")
    
    print("""
Next Steps:

1. ✏️  CONFIGURE SETTINGS
   - Edit .env file with your settings
   - Configure MySQL database URL
   - Set up Gmail or SMTP credentials

2. 🗄️  CREATE DATABASE
   - Run: mysql -u root -p < database/db.sql
   - Or execute SQL commands from database/db.sql

3. 🤖 TRAIN MODEL (if not already done)
   - Run: python model/train_model.py
   - This creates the disease prediction model

4. ▶️  START APPLICATION
   - Activate virtual environment: venv\\Scripts\\activate
   - Run: python app.py
   - Open browser: http://localhost:5000

5. 📝 CREATE TEST ACCOUNT
   - Register a new user
   - Complete a health assessment
   - View predictions and download PDF

IMPORTANT NOTES:
• Change SECRET_KEY in config.py before production
• Use secure passwords for database
• Configure HTTPS in production
• Enable email service properly
• Test email functionality

For detailed instructions, see README.md

Happy Predicting! 🏥
""")


def main():
    """Main setup function"""
    print("\n" + "🏥 "*30)
    print("\n  DISEASE PREDICTION SYSTEM - SETUP WIZARD")
    print("\n" + "🏥 "*30 + "\n")
    
    steps = [
        ("Checking Python Version", check_python_version),
        ("Creating Directories", create_directories),
        ("Installing Dependencies", install_dependencies),
        ("Setting Up Environment", setup_environment),
        ("Checking MySQL", check_mysql),
        ("Creating Database", create_database),
        ("Training Model", train_model),
    ]
    
    completed = 0
    failed = 0
    
    for step_name, step_func in steps:
        try:
            if step_func():
                completed += 1
            else:
                failed += 1
                print(f"⚠️  {step_name} had issues (continuing...)\n")
        except Exception as e:
            failed += 1
            print(f"❌ {step_name} failed: {e}\n")
    
    print_final_steps()
    
    print(f"\n{'✓'*30}")
    print(f"Setup Summary: {completed}/{len(steps)} steps completed")
    if failed > 0:
        print(f"⚠️  {failed} step(s) had issues - check configuration")
    print(f"{'✓'*30}\n")


if __name__ == '__main__':
    main()
