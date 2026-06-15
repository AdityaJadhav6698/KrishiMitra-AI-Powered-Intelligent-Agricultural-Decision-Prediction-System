from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    farm = db.relationship('FarmDetails', backref='owner', uselist=False, cascade="all, delete-orphan")
    crop_predictions = db.relationship('CropPrediction', backref='farmer', lazy=True)
    disease_reports = db.relationship('DiseaseReport', backref='farmer', lazy=True)
    fertilizer_records = db.relationship('FertilizerRecord', backref='farmer', lazy=True)

class FarmDetails(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    size_acres = db.Column(db.Float, nullable=False)
    crop_type = db.Column(db.String(50), nullable=True)
    location = db.Column(db.String(150), nullable=True)
    latitude = db.Column(db.Float, nullable=True)
    longitude = db.Column(db.Float, nullable=True)
    soil_type = db.Column(db.String(50), nullable=False)
    irrigation_source = db.Column(db.String(50), nullable=False)

class CropPrediction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    n = db.Column(db.Float, nullable=False)
    p = db.Column(db.Float, nullable=False)
    k = db.Column(db.Float, nullable=False)
    ph = db.Column(db.Float, nullable=False)
    temperature = db.Column(db.Float, nullable=False)
    humidity = db.Column(db.Float, nullable=False)
    rainfall = db.Column(db.Float, nullable=False)
    recommended_crop = db.Column(db.String(50), nullable=False)
    suitability_score = db.Column(db.Float, nullable=False)
    expected_profit = db.Column(db.Float, nullable=False)
    risk_level = db.Column(db.String(20), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class DiseaseReport(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    image_name = db.Column(db.String(150), nullable=False)
    disease_name = db.Column(db.String(100), nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    infection_percentage = db.Column(db.Float, nullable=False)
    severity_level = db.Column(db.String(20), nullable=False)
    treatment = db.Column(db.Text, nullable=False)
    prevention_tips = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class FertilizerRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    crop = db.Column(db.String(50), nullable=False)
    soil_type = db.Column(db.String(50), nullable=False)
    n_level = db.Column(db.Float, nullable=False)
    p_level = db.Column(db.Float, nullable=False)
    k_level = db.Column(db.Float, nullable=False)
    deficiency = db.Column(db.String(100), nullable=False)
    recommended_fertilizer = db.Column(db.String(100), nullable=False)
    quantity_recommendation = db.Column(db.String(50), nullable=False)
    improvement_plan = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
