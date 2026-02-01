"""
Main Flask Application for Disease Prediction System
Handles routing, authentication, predictions, and report generation
"""
import os
import numpy as np
from datetime import datetime, timedelta
from flask import Flask, render_template, request, redirect, url_for, session, flash, send_file
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, SelectField, IntegerField, FloatField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError, Length
from werkzeug.security import generate_password_hash, check_password_hash
import tensorflow as tf
from tensorflow import keras

from config import config, Config
from database.models import db, User, Prediction, EmailLog, AuditLog
from utils.auth import (
    login_required, admin_required, validate_email, validate_password,
    validate_username, get_current_user, generate_session, clear_session, get_user_ip
)
from utils.email_service import mail, init_mail, send_prediction_email
from utils.pdf_report import generate_quick_report
from model.preprocess import DataPreprocessor

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(config['development'])

# Initialize extensions
db.init_app(app)
mail.init_app(app)

# Load ML model and preprocessor
MODEL = None
PREPROCESSOR = None

def load_model():
    """Load the trained disease prediction model"""
    global MODEL, PREPROCESSOR
    try:
        model_path = 'model/disease_model.h5'
        preprocessor_path = 'model/preprocessor.pkl'
        
        if os.path.exists(model_path) and os.path.exists(preprocessor_path):
            MODEL = keras.models.load_model(model_path)
            PREPROCESSOR = DataPreprocessor.load(preprocessor_path)
            print("✓ Model and preprocessor loaded successfully")
        else:
            print("⚠ Model files not found. Please run train_model.py first.")
    except Exception as e:
        print(f"✗ Error loading model: {str(e)}")


# Forms Definition
class LoginForm(FlaskForm):
    """Login form"""
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Login')


class RegisterForm(FlaskForm):
    """Registration form"""
    first_name = StringField('First Name', validators=[DataRequired(), Length(min=2, max=80)])
    last_name = StringField('Last Name', validators=[DataRequired(), Length(min=2, max=80)])
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=20)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=8)])
    confirm_password = PasswordField('Confirm Password', validators=[
        DataRequired(),
        EqualTo('password', message='Passwords must match')
    ])
    submit = SubmitField('Create Account')

    def validate_username(self, username):
        """Check if username is unique"""
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('Username already taken.')

    def validate_email(self, email):
        """Check if email is unique"""
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('Email already registered.')


class PredictionForm(FlaskForm):
    """Health data form for prediction"""
    # Personal Information
    age = IntegerField('Age', validators=[DataRequired()])
    gender = SelectField('Gender', choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')])
    weight = FloatField('Weight (kg)', validators=[DataRequired()])
    height = FloatField('Height (cm)', validators=[DataRequired()])
    
    # Health Metrics
    systolic = IntegerField('Systolic Blood Pressure (mmHg)', validators=[DataRequired()])
    diastolic = IntegerField('Diastolic Blood Pressure (mmHg)', validators=[DataRequired()])
    heart_rate = IntegerField('Heart Rate (bpm)', validators=[DataRequired()])
    temperature = FloatField('Body Temperature (°C)', validators=[DataRequired()])
    oxygen_level = FloatField('Oxygen Level (SpO₂) %', validators=[DataRequired()])
    
    # Lifestyle
    activity_level = SelectField('Physical Activity Level', 
        choices=[('Sedentary', 'Sedentary'), ('Light', 'Light'), ('Moderate', 'Moderate'), ('Vigorous', 'Vigorous')])
    smoking = BooleanField('Smoking Habit')
    alcohol = BooleanField('Alcohol Consumption')
    
    # Symptoms
    fever = BooleanField('Fever')
    headache = BooleanField('Headache')
    cough = BooleanField('Cough')
    chest_pain = BooleanField('Chest Pain')
    fatigue = BooleanField('Fatigue')
    shortness_breath = BooleanField('Shortness of Breath')
    nausea = BooleanField('Nausea')
    
    submit = SubmitField('Get Prediction')


# Routes
@app.before_request
def before_request():
    """Before request handler"""
    session.permanent = True
    app.permanent_session_lifetime = timedelta(days=7)


@app.route('/')
def index():
    """Home page - redirect to dashboard or login"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))


@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration route"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    
    form = RegisterForm()
    if form.validate_on_submit():
        try:
            # Validate password strength
            is_valid, msg = validate_password(form.password.data)
            if not is_valid:
                flash(msg, 'error')
                return render_template('register.html', form=form)
            
            # Validate username
            is_valid, msg = validate_username(form.username.data)
            if not is_valid:
                flash(msg, 'error')
                return render_template('register.html', form=form)
            
            # Create new user
            user = User(
                email=form.email.data.lower(),
                username=form.username.data,
                first_name=form.first_name.data,
                last_name=form.last_name.data
            )
            user.set_password(form.password.data)
            
            db.session.add(user)
            db.session.commit()
            
            # Log action
            AuditLog.log_action(user.user_id, 'User Registration', f'User registered: {user.email}', get_user_ip())
            
            flash('Account created successfully! Please log in.', 'success')
            return redirect(url_for('login'))
        
        except Exception as e:
            db.session.rollback()
            flash(f'Registration error: {str(e)}', 'error')
    
    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login route"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        try:
            user = User.query.filter_by(email=form.email.data.lower()).first()
            
            if user is None or not user.check_password(form.password.data):
                flash('Invalid email or password.', 'error')
                AuditLog.log_action(None, 'Login Failed', f'Failed login attempt for: {form.email.data}', get_user_ip())
                return render_template('login.html', form=form)
            
            if not user.is_active:
                flash('Account is disabled. Contact support.', 'error')
                return render_template('login.html', form=form)
            
            # Create session
            generate_session(user.user_id, user.role, form.remember_me.data)
            
            # Log action
            AuditLog.log_action(user.user_id, 'Login Successful', f'User logged in', get_user_ip())
            
            flash(f'Welcome, {user.first_name}!', 'success')
            next_page = request.args.get('next')
            
            return redirect(next_page) if next_page else redirect(url_for('dashboard'))
        
        except Exception as e:
            flash(f'Login error: {str(e)}', 'error')
    
    return render_template('login.html', form=form)


@app.route('/logout')
@login_required
def logout():
    """User logout route"""
    user_id = session.get('user_id')
    AuditLog.log_action(user_id, 'Logout', 'User logged out', get_user_ip())
    clear_session()
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))


@app.route('/dashboard')
@login_required
def dashboard():
    """Dashboard route"""
    try:
        user = get_current_user()
        
        # Get user predictions
        predictions = Prediction.query.filter_by(user_id=user.user_id).order_by(
            Prediction.created_at.desc()
        ).all()
        
        # Calculate statistics
        total_predictions = len(predictions)
        high_risk_count = len([p for p in predictions if p.risk_level == 'high'])
        last_prediction_date = predictions[0].created_at if predictions else None
        
        # Get recent predictions (last 5)
        recent_predictions = predictions[:5]
        
        return render_template('dashboard.html',
            current_user=user,
            total_predictions=total_predictions,
            high_risk_count=high_risk_count,
            last_prediction_date=last_prediction_date,
            recent_predictions=recent_predictions
        )
    except Exception as e:
        flash(f'Dashboard error: {str(e)}', 'error')
        return redirect(url_for('login'))


@app.route('/predict', methods=['GET', 'POST'])
@login_required
def predict():
    """Prediction form route"""
    form = PredictionForm()
    
    if form.validate_on_submit():
        try:
            if MODEL is None or PREPROCESSOR is None:
                flash('Model not available. Please try again later.', 'error')
                return render_template('predict.html', form=form)
            
            user = get_current_user()
            
            # Get symptoms list
            symptoms = []
            if form.fever.data: symptoms.append('Fever')
            if form.headache.data: symptoms.append('Headache')
            if form.cough.data: symptoms.append('Cough')
            if form.chest_pain.data: symptoms.append('Chest Pain')
            if form.fatigue.data: symptoms.append('Fatigue')
            if form.shortness_breath.data: symptoms.append('Shortness of Breath')
            if form.nausea.data: symptoms.append('Nausea')
            
            # Preprocess input data
            X = PREPROCESSOR.transform(
                age=form.age.data,
                gender=form.gender.data,
                weight=form.weight.data,
                height=form.height.data,
                systolic=form.systolic.data,
                diastolic=form.diastolic.data,
                heart_rate=form.heart_rate.data,
                temperature=form.temperature.data,
                oxygen_level=form.oxygen_level.data,
                smoking=form.smoking.data,
                alcohol=form.alcohol.data,
                activity_level=form.activity_level.data,
                fever=form.fever.data,
                headache=form.headache.data,
                cough=form.cough.data,
                chest_pain=form.chest_pain.data,
                fatigue=form.fatigue.data,
                shortness_breath=form.shortness_breath.data,
                nausea=form.nausea.data
            )
            
            # Make prediction
            prediction_output = MODEL.predict(X, verbose=0)
            predicted_class = np.argmax(prediction_output[0])
            confidence_score = float(prediction_output[0][predicted_class])
            
            # Map disease class
            disease_classes = Config.DISEASE_CLASSES
            predicted_disease = disease_classes.get(predicted_class, 'Unknown')
            
            # Determine risk level
            if confidence_score >= 0.7:
                risk_level = 'high'
            elif confidence_score >= 0.4:
                risk_level = 'medium'
            else:
                risk_level = 'low'
            
            # Save prediction to database
            prediction = Prediction(
                user_id=user.user_id,
                age=form.age.data,
                gender=form.gender.data,
                weight=form.weight.data,
                height=form.height.data,
                blood_pressure_systolic=form.systolic.data,
                blood_pressure_diastolic=form.diastolic.data,
                heart_rate=form.heart_rate.data,
                body_temperature=form.temperature.data,
                oxygen_level=form.oxygen_level.data,
                smoking_habit=form.smoking.data,
                alcohol_consumption=form.alcohol.data,
                physical_activity_level=form.activity_level.data,
                fever=form.fever.data,
                headache=form.headache.data,
                cough=form.cough.data,
                chest_pain=form.chest_pain.data,
                fatigue=form.fatigue.data,
                shortness_of_breath=form.shortness_breath.data,
                nausea=form.nausea.data,
                predicted_disease=predicted_disease,
                confidence_score=confidence_score,
                risk_level=risk_level
            )
            
            db.session.add(prediction)
            db.session.commit()
            
            # Log action
            AuditLog.log_action(user.user_id, 'Prediction Created',
                f'Prediction: {predicted_disease} ({confidence_score:.2%})', get_user_ip())
            
            # Send email with results
            try:
                prediction_data = {
                    'predicted_disease': predicted_disease,
                    'confidence_score': f"{confidence_score*100:.2f}",
                    'risk_level': risk_level.upper(),
                    'age': form.age.data,
                    'gender': form.gender.data,
                    'blood_pressure': f"{form.systolic.data}/{form.diastolic.data}",
                    'heart_rate': form.heart_rate.data,
                    'body_temperature': form.temperature.data,
                    'oxygen_level': form.oxygen_level.data,
                    'bmi': round(form.weight.data / ((form.height.data/100)**2), 2),
                    'symptoms': ', '.join(symptoms) if symptoms else 'None',
                    'specialist': Config.SPECIALIST_MAPPING.get(predicted_disease, 'General Practitioner'),
                    'precautions': get_precautions(predicted_disease, risk_level)
                }
                
                send_prediction_email(user.email, user.get_full_name(), prediction_data)
                
                # Log email send
                email_log = EmailLog(
                    user_id=user.user_id,
                    prediction_id=prediction.prediction_id,
                    recipient_email=user.email,
                    subject=f"Your Disease Prediction Report - {predicted_disease}",
                    sent_status='sent'
                )
                db.session.add(email_log)
                db.session.commit()
                
            except Exception as e:
                print(f"Email send error: {str(e)}")
                email_log = EmailLog(
                    user_id=user.user_id,
                    prediction_id=prediction.prediction_id,
                    recipient_email=user.email,
                    subject=f"Your Disease Prediction Report",
                    sent_status='failed',
                    error_message=str(e)
                )
                db.session.add(email_log)
                db.session.commit()
            
            flash('Prediction completed! Email sent to you.', 'success')
            return redirect(url_for('view_result', prediction_id=prediction.prediction_id))
        
        except Exception as e:
            db.session.rollback()
            flash(f'Prediction error: {str(e)}', 'error')
    
    return render_template('predict.html', form=form)


@app.route('/result/<int:prediction_id>')
@login_required
def view_result(prediction_id):
    """View prediction result route"""
    try:
        prediction = Prediction.query.get_or_404(prediction_id)
        
        # Verify ownership
        if prediction.user_id != session['user_id']:
            flash('Unauthorized access.', 'error')
            return redirect(url_for('dashboard'))
        
        # Get symptoms
        symptoms = []
        if prediction.fever: symptoms.append('Fever')
        if prediction.headache: symptoms.append('Headache')
        if prediction.cough: symptoms.append('Cough')
        if prediction.chest_pain: symptoms.append('Chest Pain')
        if prediction.fatigue: symptoms.append('Fatigue')
        if prediction.shortness_of_breath: symptoms.append('Shortness of Breath')
        if prediction.nausea: symptoms.append('Nausea')
        
        recommendation_specialist = Config.SPECIALIST_MAPPING.get(
            prediction.predicted_disease, 'General Practitioner'
        )
        
        return render_template('result.html',
            result=prediction,
            symptoms=symptoms,
            recommendation_specialist=recommendation_specialist
        )
    
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
        return redirect(url_for('dashboard'))


@app.route('/download-pdf/<int:prediction_id>')
@login_required
def download_pdf(prediction_id):
    """Download PDF report route"""
    try:
        prediction = Prediction.query.get_or_404(prediction_id)
        
        # Verify ownership
        if prediction.user_id != session['user_id']:
            flash('Unauthorized access.', 'error')
            return redirect(url_for('dashboard'))
        
        user = prediction.user
        
        # Prepare data for PDF
        symptoms = []
        if prediction.fever: symptoms.append('Fever')
        if prediction.headache: symptoms.append('Headache')
        if prediction.cough: symptoms.append('Cough')
        if prediction.chest_pain: symptoms.append('Chest Pain')
        if prediction.fatigue: symptoms.append('Fatigue')
        if prediction.shortness_of_breath: symptoms.append('Shortness of Breath')
        if prediction.nausea: symptoms.append('Nausea')
        
        prediction_info = {
            'age': prediction.age,
            'gender': prediction.gender,
            'weight': prediction.weight,
            'height': prediction.height,
            'bmi': prediction.get_bmi(),
            'bmi_category': prediction.get_bmi_category(),
            'blood_pressure': f"{prediction.blood_pressure_systolic}/{prediction.blood_pressure_diastolic}",
            'heart_rate': prediction.heart_rate,
            'body_temperature': prediction.body_temperature,
            'oxygen_level': prediction.oxygen_level,
            'physical_activity': prediction.physical_activity_level,
            'smoking': prediction.smoking_habit,
            'alcohol': prediction.alcohol_consumption,
            'predicted_disease': prediction.predicted_disease,
            'confidence_score': round(prediction.confidence_score * 100, 2),
            'risk_level': prediction.risk_level,
            'specialist': Config.SPECIALIST_MAPPING.get(prediction.predicted_disease, 'General Practitioner'),
            'precautions': get_precautions(prediction.predicted_disease, prediction.risk_level),
            'symptoms': symptoms,
            'all_scores': {}
        }
        
        # Generate PDF
        pdf_path = generate_quick_report(
            user.get_full_name(),
            user.email,
            prediction_info,
            f"prediction_report_{prediction_id}.pdf"
        )
        
        if pdf_path and os.path.exists(pdf_path):
            return send_file(pdf_path, as_attachment=True, download_name=os.path.basename(pdf_path))
        else:
            flash('Error generating PDF.', 'error')
            return redirect(url_for('view_result', prediction_id=prediction_id))
    
    except Exception as e:
        flash(f'PDF download error: {str(e)}', 'error')
        return redirect(url_for('dashboard'))


def get_precautions(disease, risk_level):
    """Get precautions for a disease and risk level"""
    precautions_map = {
        'Common Cold': 'Rest well, drink fluids, use saline nasal drops, avoid close contact with others.',
        'Influenza (Flu)': 'Take antiviral medications, get plenty of rest, stay hydrated, and consult a doctor.',
        'COVID-19': 'Isolate yourself, monitor symptoms, maintain oxygen levels, and seek medical care if needed.',
        'Pneumonia': 'Seek immediate medical attention, take prescribed antibiotics, rest, and stay hydrated.',
        'Tuberculosis': 'Get tested, start treatment immediately, take all medications as prescribed, ensure good ventilation.',
        'Asthma': 'Use inhalers as prescribed, avoid triggers, maintain a clean environment, and seek help if having difficulty breathing.',
        'Allergies': 'Identify and avoid allergens, take antihistamines, use nasal sprays, consult an allergist.',
        'Healthy': 'Maintain a healthy lifestyle with balanced diet, regular exercise, and adequate sleep.',
        'Bronchitis': 'Get adequate rest, stay hydrated, avoid irritants, and cough suppressants if needed.'
    }
    
    return precautions_map.get(disease, 'Consult with a healthcare professional for proper guidance.')


# Error handlers
@app.errorhandler(404)
def page_not_found(error):
    """404 error handler"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    """500 error handler"""
    db.session.rollback()
    return render_template('500.html'), 500


# CLI commands
@app.shell_context_processor
def make_shell_context():
    """Make shell context for flask shell"""
    return {'db': db, 'User': User, 'Prediction': Prediction}


if __name__ == '__main__':
    with app.app_context():
        # Create database tables
        db.create_all()
        
        # Load model
        load_model()
        
        # Run app
        app.run(debug=True, host='0.0.0.0', port=5000)
