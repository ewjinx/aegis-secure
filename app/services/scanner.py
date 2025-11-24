import pyclamd
from flask import current_app
import io

def scan_file(file_storage):
    """
    Scans a file using ClamAV.
    Returns (is_safe, message).
    """
    # TEMPORARY: Disable scanning for Render deployment without Docker
    return True, "Scan disabled (Render compatibility)"

    # try:
    #     # Connect to ClamAV
    #     cd = pyclamd.ClamdNetworkSocket(
    #         host=current_app.config['CLAMD_HOST'], 
    #         port=current_app.config['CLAMD_PORT']
    #     )
        
    #     if not cd.ping():
    #         # Fallback for dev/testing if scanner not available
    #         print("Warning: ClamAV not connected. Skipping scan.")
    #         return True, "Scanner unavailable, skipping."

    #     # Scan stream
    #     # file_storage.stream is a file-like object. 
    #     # We need to make sure we are at the start.
    #     file_storage.seek(0)
    #     result = cd.scan_stream(file_storage.stream)
    #     file_storage.seek(0) # Reset for next operations

    #     if result is None:
    #         return True, "Clean"
    #     else:
    #         return False, f"Found {result['stream']}"

    # except Exception as e:
    #     print(f"ClamAV Error: {e}")
    #     file_storage.seek(0) # Ensure reset even on error
    #     return True, f"Scan Error: {e}"
