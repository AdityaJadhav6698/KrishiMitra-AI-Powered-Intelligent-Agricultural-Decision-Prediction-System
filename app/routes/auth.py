from functools import wraps
from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from app.models import db, User, FarmDetails

auth_bp = Blueprint('auth', __name__)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password_hash, password):
            session['user_id'] = user.id
            session['user_name'] = user.name
            flash(f'Welcome back, {user.name}!', 'success')
            return redirect(url_for('dashboard.index'))
        else:
            flash('Invalid username or password.', 'danger')
            
    return render_template('login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        username = request.form.get('username')
        password = request.form.get('password')
        location = request.form.get('location', 'Gujarat')
        size_acres = request.form.get('size_acres', '2.5')
        crop_type = request.form.get('crop_type', 'Tomato')
        
        # Validations
        if not name or not email or not username or not password:
            flash('Name, Email, Username and Password are required fields.', 'danger')
            return render_template('register.html')
            
        existing_user = User.query.filter((User.username == username) | (User.email == email)).first()
        if existing_user:
            flash('Username or Email already exists.', 'danger')
            return render_template('register.html')
            
        # Parse numbers safely
        try:
            size_acres_val = float(size_acres)
        except ValueError:
            size_acres_val = 2.5
            
        hashed_password = generate_password_hash(password)
        new_user = User(name=name, email=email, username=username, password_hash=hashed_password, location=location)
        
        # Setup Default Farm Details based on registration inputs
        default_farm = FarmDetails(
            size_acres=size_acres_val,
            crop_type=crop_type,
            location=location,
            latitude=22.3072, # Gujarat coordinates default
            longitude=73.1812,
            soil_type='Black', # Default soil
            irrigation_source='Well Water' # Default irrigation
        )
        new_user.farm = default_farm
        
        db.session.add(new_user)
        db.session.commit()
        
        flash('Registration successful! You can now log in.', 'success')
        return redirect(url_for('auth.login'))
        
    return render_template('register.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully.', 'info')
    return redirect(url_for('dashboard.home'))
