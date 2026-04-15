"""
Simple Energy Forecasting Backend - All in One
"""
from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import joblib
import os
from datetime import datetime

app = Flask(__name__, template_folder='templates')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///energy.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
CORS(app)

# ============================================================================
# DATABASE MODELS
# ============================================================================

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True)
    email = db.Column(db.String(120), unique=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Prediction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    model_type = db.Column(db.String(50))  # 'household' or 'industry'
    input_data = db.Column(db.String(500))
    predicted_value = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# ============================================================================
# LOAD ML MODELS
# ============================================================================

def load_model(model_type):
    """Load ML model"""
    try:
        if model_type == 'household':
            return joblib.load('energy_model_house.pkl')
        else:
            return joblib.load('energy_model.pkl')
    except:
        return None

# ============================================================================
# ROUTES
# ============================================================================

@app.route('/')
@app.route('/homepage.html')
def index():
    """Home page"""
    return render_template('homepage.html')

@app.route('/health')
def health():
    """Health check"""
    return jsonify({'status': 'OK', 'message': 'Server is running'})

# Prediction Pages
@app.route('/predict/household')
@app.route('/household_prediction.html')
def household_page():
    return render_template('household_prediction.html')

@app.route('/predict/industry')
@app.route('/industry_prediction.html')
def industry_page():
    return render_template('industry_prediction.html')

@app.route('/predict/household_season')
@app.route('/household_season.html')
def household_season_page():
    return render_template('household_season.html')

@app.route('/predict/industry_season')
@app.route('/industry_season.html')
def industry_season_page():
    return render_template('industry_season.html')

@app.route('/dashboard/household')
@app.route('/household_dashboard.html')
def household_dashboard_page():
    return render_template('household_dashboard.html')

@app.route('/dashboard/industry')
@app.route('/industry_dashboard.html')
def industry_dashboard_page():
    return render_template('industry_dashboard.html')

# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.route('/api/users', methods=['POST'])
def create_user():
    """Create user"""
    data = request.json
    try:
        user = User(username=data['username'], email=data['email'])
        db.session.add(user)
        db.session.commit()
        return jsonify({'id': user.id, 'username': user.username, 'email': user.email}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/users/<int:user_id>')
def get_user(user_id):
    """Get user"""
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify({'id': user.id, 'username': user.username, 'email': user.email})

@app.route('/api/users')
def list_users():
    """List all users"""
    users = User.query.all()
    return jsonify([{'id': u.id, 'username': u.username, 'email': u.email} for u in users])

@app.route('/api/predict', methods=['POST'])
def predict():
    """Make prediction"""
    data = request.json
    model_type = data.get('model_type', 'household')
    features = data.get('features')
    user_id = data.get('user_id')
    
    if not features:
        return jsonify({'error': 'Features required'}), 400
    
    # Load model
    model = load_model(model_type)
    if not model:
        return jsonify({'error': f'{model_type} model not found'}), 400
    
    try:
        # Make prediction
        prediction_value = float(model.predict([features])[0])
        
        # Save to database if user_id provided
        if user_id:
            pred = Prediction(user_id=user_id, model_type=model_type, 
                            input_data=str(features), predicted_value=prediction_value)
            db.session.add(pred)
            db.session.commit()
        
        return jsonify({
            'prediction': prediction_value,
            'model_type': model_type,
            'success': True
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/predictions/<int:user_id>')
def get_predictions(user_id):
    """Get user predictions"""
    predictions = Prediction.query.filter_by(user_id=user_id).all()
    return jsonify([{
        'id': p.id,
        'model_type': p.model_type,
        'predicted_value': p.predicted_value,
        'created_at': p.created_at.isoformat()
    } for p in predictions])

@app.route('/api/info')
def api_info():
    """API information"""
    return jsonify({
        'app': 'Energy Forecasting',
        'version': '1.0',
        'endpoints': {
            'users': 'POST /api/users, GET /api/users, GET /api/users/<id>',
            'predict': 'POST /api/predict (model_type, features, user_id)',
            'history': 'GET /api/predictions/<user_id>'
        }
    })

# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(e):
    return jsonify({'error': 'Server error'}), 500

# ============================================================================
# RUN
# ============================================================================

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    print("\n" + "="*50)
    print("Energy Forecasting Backend")
    print("="*50)
    print("Running on: http://localhost:5000")
    print("="*50 + "\n")
    app.run(debug=True, port=5000)
