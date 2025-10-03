from flask import Flask, render_template, redirect, url_for, request, flash, jsonify
from ingest import ingest_csv_to_db
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os
import json

from models import db, User, MotorReading
from ingest import ingest_csv_to_db
from predict import ForecastModel

def create_app(config_object='config.Config'):
    app = Flask(__name__, template_folder='templates')
    app.config.from_object(config_object)

    db.init_app(app)
    Migrate(app, db)

    login_manager = LoginManager()
    login_manager.login_view = 'login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    @app.route('/')
    def index():
        return redirect(url_for('dashboard'))

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            username = request.form['username']
            password = request.form['password']
            user = User.query.filter_by(username=username).first()
            if user and check_password_hash(user.password_hash, password):
                login_user(user)
                return redirect(url_for('dashboard'))
            flash('Usuário ou senha inválidos', 'danger')
        return render_template('login.html')

    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        return redirect(url_for('login'))

    @app.route('/admin/ingest')
    @login_required
    def do_ingest():
        # Rota para ingestão (pode deixar protegida)
        count = ingest_csv_to_db()  # sem passar argumento
        print(f"Registros inseridos: {count}")
        return redirect(url_for("dashboard")) 

    @app.route('/dashboard')
    @login_required
    def dashboard():
        # Carrega dados agregados para gráficos
        # Exemplo: agregação por minuto/hora
        limit_kw = current_user.contracted_limit_kw or app.config.get('DEFAULT_CONTRACTED_KW', 10)

        # Query readings
        readings = MotorReading.query.order_by(MotorReading.timestamp).all()
        timestamps = [r.timestamp.isoformat() for r in readings]
        powers = [r.power_kw for r in readings]

        # Forecast
        fm = ForecastModel()
        forecast_ts, forecast_values = fm.forecast_from_readings(readings, steps=12)  # próximo 12 períodos
        will_exceed = any(v > limit_kw for v in forecast_values)

        return render_template('dashboard.html',
                               timestamps=json.dumps(timestamps),
                               powers=json.dumps(powers),
                               forecast_ts=json.dumps([t.isoformat() for t in forecast_ts]),
                               forecast_values=json.dumps(forecast_values),
                               limit_kw=limit_kw,
                               will_exceed=will_exceed)

    @app.route('/api/summary')
    @login_required
    def api_summary():
        # Retornar JSON com resumo: consumo atual, limite, previsão e flag
        limit_kw = current_user.contracted_limit_kw or app.config.get('DEFAULT_CONTRACTED_KW', 10)
        last = MotorReading.query.order_by(MotorReading.timestamp.desc()).first()
        last_power = last.power_kw if last else 0.0

        readings = MotorReading.query.order_by(MotorReading.timestamp).all()
        fm = ForecastModel()
        _, forecast_values = fm.forecast_from_readings(readings, steps=12)
        will_exceed = any(v > limit_kw for v in forecast_values)

        return jsonify({
            'last_power_kw': last_power,
            'limit_kw': limit_kw,
            'will_exceed': will_exceed,
            'forecast_next': forecast_values
        })

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)