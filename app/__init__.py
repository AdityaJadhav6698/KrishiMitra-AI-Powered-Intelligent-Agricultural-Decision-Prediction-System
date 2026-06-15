import os
from flask import Flask
from app.models import db
from app.ml.loader import load_all_models

def create_app():
    app = Flask(__name__)
    app.secret_key = 'krishimitra_secret_key_for_hackathon_presentation'
    
    # Configure directories relative to project root (parent of app package)
    APP_DIR = os.path.abspath(os.path.dirname(__file__))
    ROOT_DIR = os.path.abspath(os.path.join(APP_DIR, '..'))
    
    db_dir = os.path.join(ROOT_DIR, 'database')
    os.makedirs(db_dir, exist_ok=True)
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{os.path.join(db_dir, "farm.db")}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Uploads folder setup
    upload_dir = os.path.join(APP_DIR, 'static', 'uploads')
    os.makedirs(upload_dir, exist_ok=True)
    app.config['UPLOAD_FOLDER'] = upload_dir
    
    # Initialize DB
    db.init_app(app)
    
    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.dashboard import dashboard_bp
    from app.routes.predictions import predictions_bp
    from app.routes.chatbot import chatbot_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(predictions_bp)
    app.register_blueprint(chatbot_bp)
    
    # Load ML/DL Models once on startup
    load_all_models(ROOT_DIR)
    
    # Create DB tables inside app context
    with app.app_context():
        db.create_all()
        
    return app
