from app import db

class FileMetadata(db.Model):
    id = db.Column(db.String(36), primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    upload_time = db.Column(db.DateTime, nullable=False)
    expiry_time = db.Column(db.DateTime, nullable=False)
    download_limit = db.Column(db.Integer, default=1)
    download_count = db.Column(db.Integer, default=0)
