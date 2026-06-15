from flask import Blueprint, render_template, request, session, redirect, url_for, flash, jsonify
from app.models import db, User, FarmDetails, CropPrediction, DiseaseReport, FertilizerRecord
from app.routes.auth import login_required

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
def home():
    return render_template('home.html')

@dashboard_bp.route('/dashboard')
@login_required
def index():
    user = User.query.get(session['user_id'])
    if not user:
        session.clear()
        return redirect(url_for('auth.login'))
        
    # Calculate statistics
    total_predictions = (CropPrediction.query.filter_by(user_id=user.id).count() + 
                         DiseaseReport.query.filter_by(user_id=user.id).count() +
                         FertilizerRecord.query.filter_by(user_id=user.id).count())
    
    recent_disease = DiseaseReport.query.filter_by(user_id=user.id).order_by(DiseaseReport.timestamp.desc()).first()
    crop_health = "Excellent"
    if recent_disease:
        if recent_disease.severity_level == 'High':
            crop_health = f"Critical ({recent_disease.disease_name})"
        elif recent_disease.severity_level == 'Medium':
            crop_health = f"Warning ({recent_disease.disease_name})"
            
    recent_crop_pred = CropPrediction.query.filter_by(user_id=user.id).order_by(CropPrediction.timestamp.desc()).first()
    expected_profit = 0
    if recent_crop_pred:
        expected_profit = recent_crop_pred.expected_profit
        
    # Weather dynamic details
    weather_risk = "Low Risk"
    
    # Retrieve reports history
    predictions = CropPrediction.query.filter_by(user_id=user.id).order_by(CropPrediction.timestamp.desc()).limit(5).all()
    diseases = DiseaseReport.query.filter_by(user_id=user.id).order_by(DiseaseReport.timestamp.desc()).limit(5).all()
    
    return render_template('dashboard.html', user=user, total_predictions=total_predictions, 
                           crop_health=crop_health, expected_profit=expected_profit, 
                           weather_risk=weather_risk, predictions=predictions, diseases=diseases)

@dashboard_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    user = User.query.get(session['user_id'])
    if not user:
        session.clear()
        return redirect(url_for('auth.login'))
        
    if request.method == 'POST':
        user.name = request.form.get('name')
        user.email = request.form.get('email')
        
        # Farm Details
        if not user.farm:
            user.farm = FarmDetails(user_id=user.id, size_acres=2.5, soil_type='Black', irrigation_source='Well Water')
            
        user.farm.size_acres = float(request.form.get('size_acres', 1.0))
        user.farm.crop_type = request.form.get('crop_type', 'Tomato')
        user.farm.soil_type = request.form.get('soil_type', 'Clay')
        user.farm.irrigation_source = request.form.get('irrigation_source', 'Rainfed')
        
        # Location picker coordinates
        lat = request.form.get('latitude')
        lng = request.form.get('longitude')
        if lat and lng:
            user.farm.latitude = float(lat)
            user.farm.longitude = float(lng)
            
        user.farm.location = request.form.get('location', user.farm.location)
        
        db.session.commit()
        flash('Profile and Farm details updated successfully!', 'success')
        return redirect(url_for('dashboard.profile'))
        
    # Retrieve all historical predictions for profile table
    history = {
        'crop': CropPrediction.query.filter_by(user_id=user.id).order_by(CropPrediction.timestamp.desc()).all(),
        'disease': DiseaseReport.query.filter_by(user_id=user.id).order_by(DiseaseReport.timestamp.desc()).all(),
        'fertilizer': FertilizerRecord.query.filter_by(user_id=user.id).order_by(FertilizerRecord.timestamp.desc()).all()
    }
    
    return render_template('profile.html', user=user, history=history)

@dashboard_bp.route('/weather', methods=['GET'])
def weather_api():
    location = request.args.get('location', 'Gujarat')
    
    # Deterministic simulation based on location hash
    loc_hash = sum(ord(c) for c in location)
    temp = round(26.0 + (loc_hash % 100) / 10.0, 1) # 26 - 36
    humidity = int(50 + (loc_hash % 40)) # 50 - 90 %
    
    statuses = ['Clear Sky', 'Scattered Clouds', 'Light Rain Shower', 'Heavy Rain', 'Thunderstorm']
    status = statuses[loc_hash % len(statuses)]
    
    rainfall_prob = int(80 if 'Rain' in status or 'Thunder' in status else (15 + (loc_hash % 35)))
    
    warning = "No warning"
    risk_score = 15
    if 'Thunderstorm' in status:
        warning = "Extreme Weather: Lightning and gusty winds predicted. Avoid farm work."
        risk_score = 85
    elif temp > 35 and humidity < 40:
        warning = "High Heat Index: Schedule irrigation to prevent leaf dehydration."
        risk_score = 60
    elif rainfall_prob > 75:
        warning = "Heavy Rainfall alert: Drain waterlogged channels."
        risk_score = 50
        
    return jsonify({
        'location': location,
        'temperature': temp,
        'humidity': humidity,
        'status': status,
        'rainfall_probability': rainfall_prob,
        'warning': warning,
        'risk_score': risk_score
    })
