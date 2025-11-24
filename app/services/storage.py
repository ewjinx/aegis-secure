import os
from flask import current_app

def save_file(file_id, data):
    upload_folder = current_app.config['UPLOAD_FOLDER']
    if not os.path.exists(upload_folder):
        os.makedirs(upload_folder)
    
    path = os.path.join(upload_folder, file_id)
    with open(path, 'wb') as f:
        f.write(data)

def get_file_path(file_id):
    upload_folder = current_app.config['UPLOAD_FOLDER']
    return os.path.join(upload_folder, file_id)
