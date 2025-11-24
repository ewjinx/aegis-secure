import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-prod'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///aegis.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join(os.getcwd(), 'uploads')
    MAX_CONTENT_LENGTH = 100 * 1024 * 1024  # 100MB limit
    CLAMD_HOST = os.environ.get('CLAMD_HOST') or 'localhost'
    CLAMD_PORT = int(os.environ.get('CLAMD_PORT') or 3310)
    # 24 hours in seconds
    DEFAULT_EXPIRY = 86400 
