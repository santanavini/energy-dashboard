import os
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'troque-esta-chave'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///' + os.path.join(basedir, 'app.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    CSV_PATH = os.environ.get('CSV_PATH') or '/mnt/data/simulacao_esp32_potenciometros.csv'
    DEFAULT_CONTRACTED_KW = float(os.environ.get('DEFAULT_CONTRACTED_KW') or 10.0)
