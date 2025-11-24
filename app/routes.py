from flask import Blueprint, render_template, request, send_file, current_app, jsonify
from app.models import FileMetadata, db
from app.services.encryption import encrypt_file, decrypt_file
from app.services.scanner import scan_file
from app.services.storage import save_file, get_file_path
import os
import uuid
from datetime import datetime, timedelta

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/upload', methods=['POST'])
def upload():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file part'}), 400
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No selected file'}), 400

        # 1. Scan for malware
        is_safe, message = scan_file(file)
        if not is_safe:
            return jsonify({'error': f'Malware detected: {message}'}), 400

        # 2. Encrypt file
        key = os.urandom(32) # AES-256 key
        encrypted_data = encrypt_file(file.read(), key)
        
        # 3. Save to storage
        file_id = str(uuid.uuid4())
        save_file(file_id, encrypted_data)

        # 4. Save metadata
        metadata = FileMetadata(
            id=file_id,
            filename=file.filename,
            upload_time=datetime.utcnow(),
            expiry_time=datetime.utcnow() + timedelta(seconds=current_app.config['DEFAULT_EXPIRY']),
            download_limit=1 # Default to 1 download for now
        )
        db.session.add(metadata)
        db.session.commit()

        # 5. Return link with key
        # Key is encoded in hex for URL safety
        download_link = f"{request.host_url}download/{file_id}?key={key.hex()}"
        return jsonify({'link': download_link, 'expiry': metadata.expiry_time.isoformat()})
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e), 'trace': traceback.format_exc()}), 500

@main.route('/download/<file_id>', methods=['GET', 'POST'])
def download(file_id):
    key_hex = request.args.get('key')
    if not key_hex:
        return "Missing decryption key", 400
    
    try:
        key = bytes.fromhex(key_hex)
    except ValueError:
        return "Invalid key format", 400

    metadata = FileMetadata.query.get_or_404(file_id)

    if datetime.utcnow() > metadata.expiry_time:
        return "File expired", 410
    
    if metadata.download_count >= metadata.download_limit:
        return "Download limit reached", 410

    # GET request: Show the download page (don't increment count yet)
    if request.method == 'GET':
        return render_template('download.html', filename=metadata.filename)

    # POST request: Actual download (increment count)
    # Update download count
    metadata.download_count += 1
    db.session.commit()

    encrypted_data = get_file_path(file_id)
    # In a real scenario, we might stream this. For now, read all.
    with open(encrypted_data, 'rb') as f:
        data = f.read()
    
    decrypted_data = decrypt_file(data, key)

    from io import BytesIO
    return send_file(
        BytesIO(decrypted_data),
        download_name=metadata.filename,
        as_attachment=True
    )
