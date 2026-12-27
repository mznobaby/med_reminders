from flask import Flask
from med_reminders.extensions import db
from med_reminders.extensions import migrate
from med_reminders.main import main_bp
import os
from config import DevelopmentConfig, TestingConfig, ProductionConfig

def create_app(config_name):
    app = Flask(__name__)
    
    env_name = os.getenv("APP_ENV", "development")

    if env_name == "development":
        config_class = DevelopmentConfig
    elif env_name == "testing":
        config_class = TestingConfig
    else:
        config_class = ProductionConfig

    app.config.from_object(config_class)  
    print("Using config:", config_class.__name__)   

    db.init_app(app)
    migrate.init_app(app, db)
    app.register_blueprint(main_bp)
    print(config_name)
    return app
