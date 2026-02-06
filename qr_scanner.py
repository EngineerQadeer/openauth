import cv2
import os
from urllib.parse import urlparse, parse_qs, unquote

def scan_qr_code(image_path):
    """
    Reads an image from the given path and scans for a QR code.
    Returns the decoded string if found, or None if not found or error.
    """
    if not os.path.exists(image_path):
        print(f"Error: File not found at {image_path}")
        return None
        
    img = cv2.imread(image_path)
    if img is None:
        print("Error: Could not read image.")
        return None

    detector = cv2.QRCodeDetector()
    data, bbox, _ = detector.detectAndDecode(img)
    
    if data:
        return data
    else:
        print("No QR code detected in the image.")
        return None

def parse_otpauth_uri(uri):
    """
    Parses an otpauth URI and returns (issuer, user, secret).
    Returns (None, None, None) if invalid.
    """
    try:
        parsed = urlparse(uri)
        if parsed.scheme != "otpauth":
            return None, None, None
        
        # path is usually /type/label
        # label can be "Issuer:User" or just "User"
        path_parts = parsed.path.strip('/').split('/')
        if len(path_parts) >= 2:
            label = unquote(path_parts[1])
        elif len(path_parts) == 1:
            label = unquote(path_parts[0])
        else:
            label = ""

        params = parse_qs(parsed.query)
        secret = params.get('secret', [None])[0]
        issuer = params.get('issuer', [None])[0]
        
        user = label
        if ':' in label:
            parts = label.split(':', 1)
            if not issuer:
                issuer = parts[0]
            user = parts[1].strip()
        
        # Fallback if issuer is still missing
        if not issuer:
            issuer = "Unknown"
            
        return issuer, user, secret
    except Exception as e:
        print(f"Error parsing URI: {e}")
        return None, None, None
