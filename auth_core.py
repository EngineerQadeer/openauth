import pyotp
import time

def generate_totp(secret):
    """Generates a Time-based One-Time Password."""
    try:
        totp = pyotp.TOTP(secret)
        return totp.now()
    except Exception as e:
        return f"Error: {str(e)}"

def generate_hotp(secret, count):
    """Generates a HMAC-based One-Time Password."""
    try:
        hotp = pyotp.HOTP(secret)
        return hotp.at(count)
    except Exception as e:
        return f"Error: {str(e)}"

def verify_totp(secret, otp):
    """Verifies a TOTP code."""
    try:
        totp = pyotp.TOTP(secret)
        return totp.verify(otp)
    except:
        return False
