from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    contracted_limit_kw = db.Column(db.Float, nullable=True)  # limite contratado por usuário/empresa
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class MotorReading(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, index=True, nullable=False)
    motor_id = db.Column(db.String(50), nullable=True)
    voltage = db.Column(db.Float)
    current = db.Column(db.Float)
    power_kw = db.Column(db.Float)  # registro em kW
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
