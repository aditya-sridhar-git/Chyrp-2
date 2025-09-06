from flask import Flask, jsonify, request, session
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from config import Config
from datetime import timedelta
import os

db = SQLAlchemy()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Session configuration
    app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=24)
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SECURE'] = os.environ.get('FLASK_ENV') == 'production'
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax' if os.environ.get('FLASK_ENV') == 'development' else 'None'

    # Initialize extensions
    db.init_app(app)

    with app.app_context():
        db.create_all()
    
    # Configure CORS for same-domain deployment
    if os.environ.get('FLASK_ENV') == 'development':
        # Development - allow localhost:3000
        CORS(app, origins=["http://localhost:3000"], supports_credentials=True)
    else:
        # Production - allow same origin (frontend and backend on same domain)
        CORS(app, supports_credentials=True)
    
    # Import and register blueprints
    from app.routes import main
    app.register_blueprint(main)
    
    return app
