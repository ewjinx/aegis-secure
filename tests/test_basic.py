import unittest
import os
import io
from app import create_app, db
from app.models import FileMetadata
from config import Config

class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    UPLOAD_FOLDER = 'test_uploads'
    WTF_CSRF_ENABLED = False

class BasicTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app(TestConfig)
        self.client = self.app.test_client()
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()
        if not os.path.exists('test_uploads'):
            os.makedirs('test_uploads')

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()
        # Clean up test uploads
        import shutil
        if os.path.exists('test_uploads'):
            shutil.rmtree('test_uploads')

    def test_upload_and_download(self):
        # 1. Upload
        data = {'file': (io.BytesIO(b'test content'), 'test.txt')}
        response = self.client.post('/upload', data=data, content_type='multipart/form-data')
        self.assertEqual(response.status_code, 200)
        json_data = response.get_json()
        self.assertIn('link', json_data)
        
        link = json_data['link']
        # Extract file_id and key from link
        # Format: http://localhost/download/<file_id>?key=<key>
        parts = link.split('/download/')
        file_id_and_query = parts[1]
        file_id, query = file_id_and_query.split('?')
        key = query.split('=')[1]

        # 2. Verify DB
        metadata = FileMetadata.query.get(file_id)
        self.assertIsNotNone(metadata)
        self.assertEqual(metadata.filename, 'test.txt')

        # 3. Download
        download_response = self.client.get(f'/download/{file_id}?key={key}')
        self.assertEqual(download_response.status_code, 200)
        self.assertEqual(download_response.data, b'test content')

    def test_download_limit(self):
        # 1. Upload
        data = {'file': (io.BytesIO(b'limit test'), 'limit.txt')}
        response = self.client.post('/upload', data=data, content_type='multipart/form-data')
        json_data = response.get_json()
        link = json_data['link']
        
        parts = link.split('/download/')
        file_id_and_query = parts[1]
        
        # 2. Download once (should succeed)
        self.client.get(f'/download/{file_id_and_query}')
        
        # 3. Download again (should fail due to default limit of 1)
        response_2 = self.client.get(f'/download/{file_id_and_query}')
        self.assertEqual(response_2.status_code, 410) # Gone

if __name__ == "__main__":
    unittest.main()
