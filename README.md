# Aegis Secure File Sharing

Aegis is a secure, anonymous, and ephemeral file sharing platform designed for privacy and security. It allows users to upload files which are encrypted, scanned for malware, and automatically deleted after being accessed or expiring.

## Features

-   **End-to-End Security**: Files are encrypted using AES-256 before storage. The decryption key is generated on upload and is part of the shareable link; it is never stored on the server.
-   **Anonymous**: No user accounts or registration required.
-   **Malware Protection**: Integrated ClamAV scanning ensures all uploaded files are safe.
-   **Ephemeral Storage**:
    -   **Burn After Reading**: Files are automatically deleted after a single download.
    -   **Auto-Expiry**: Files automatically expire and are deleted after 24 hours if not accessed.
-   **Large File Support**: Supports file uploads up to 100MB.

## Tech Stack

-   **Backend**: Python, Flask
-   **Database**: SQLite (Development), PostgreSQL (Production)
-   **Encryption**: `cryptography` library (Fernet/AES-256)
-   **Malware Scanning**: `pyclamd` (ClamAV)
-   **Server**: Gunicorn

## Installation

### Prerequisites

-   Python 3.8+
-   ClamAV Daemon (`clamd`) running locally or accessible via network.

### Local Setup

1.  **Clone the repository**
    ```bash
    git clone https://github.com/ewjinx/aegis-secure.git
    cd aegis-secure
    ```

2.  **Create and activate a virtual environment**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    ```

3.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configuration**
    Create a `.env` file in the root directory (optional for dev, uses defaults):
    ```env
    SECRET_KEY=your-secret-key
    DATABASE_URL=sqlite:///aegis.db
    CLAMD_HOST=localhost
    CLAMD_PORT=3310
    ```

5.  **Run the application**
    ```bash
    flask run
    ```
    The app will be available at `http://localhost:5000`.

## Testing

Run the test suite to verify functionality:

```bash
python -m unittest discover tests
```

## Deployment

This project is configured for deployment on **Render**.

1.  Create a new Web Service on Render connected to your repo.
2.  Set the **Build Command**: `pip install -r requirements.txt`
3.  Set the **Start Command**: `gunicorn run:app`
4.  Add Environment Variables:
    -   `SECRET_KEY`: A strong random string.
    -   `DATABASE_URL`: Your production database URL (e.g., Render PostgreSQL).
    -   `CLAMD_HOST` / `CLAMD_PORT`: Connection details for your ClamAV instance.

## License

[MIT](LICENSE)
