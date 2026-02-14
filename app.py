from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app(config_name='default'):
    """Factory pattern para criar app Flask"""
    from config import config
    
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Inicializar banco de dados
    db.init_app(app)
    
    with app.app_context():
        db.create_all()
    
    return app
