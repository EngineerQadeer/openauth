import json
import os
import base64
import time
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from utils import get_vault_path, ensure_config_dir, get_config_dir

class SessionManager:
    def __init__(self):
        self.session_file = get_config_dir() / "session.key"
        self.timeout = 300  # 5 minutes

    def save_session(self, key):
        ensure_config_dir()
        with open(self.session_file, "wb") as f:
            f.write(key)
        # Set permissions to read/write only by owner (Unix)
        try:
            os.chmod(self.session_file, 0o600)
        except:
            pass # Windows handles permissions differently

    def load_session(self):
        if not self.session_file.exists():
            return None
        
        # Check expiry
        if time.time() - self.session_file.stat().st_mtime > self.timeout:
            self.clear_session()
            return None

        with open(self.session_file, "rb") as f:
            return f.read()

    def clear_session(self):
        if self.session_file.exists():
            os.remove(self.session_file)

class VaultManager:
    def __init__(self, password=None, key=None):
        self.vault_path = get_vault_path()
        self.salt_file = self.vault_path.parent / "vault.salt"
        
        if key:
            self.key = key
        elif password:
            self.password = password.encode()
            self.key = None # Derived on demand if salt exists
        else:
            raise ValueError("Either password or key must be provided")

    def _derive_key(self, salt):
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        return base64.urlsafe_b64encode(kdf.derive(self.password))

    def _get_or_create_salt(self):
        if self.salt_file.exists():
            with open(self.salt_file, "rb") as f:
                return f.read()
        else:
            # CRITICAL SAFETY CHECK:
            # If the vault exists but salt is missing, DO NOT regenerate salt.
            # That would make the vault permanently undecryptable (like what just happened).
            if self.vault_path.exists():
                raise FileNotFoundError(
                    "CRITICAL ERROR: 'vault.enc' exists but 'vault.salt' is missing! "
                    "Cannot derive the correct key. Your vault is corrupted or incomplete."
                )

            salt = os.urandom(16)
            ensure_config_dir()
            with open(self.salt_file, "wb") as f:
                f.write(salt)
            return salt

    def get_key(self):
        if self.key:
            return self.key
        salt = self._get_or_create_salt()
        self.key = self._derive_key(salt)
        return self.key

    def load_vault(self):
        if not self.vault_path.exists():
            return {"accounts": []}

        key = self.get_key()
        f = Fernet(key)

        try:
            with open(self.vault_path, "rb") as file:
                encrypted_data = file.read()
            
            decrypted_data = f.decrypt(encrypted_data)
            return json.loads(decrypted_data)
        except Exception as e:
            raise ValueError("Invalid password or corrupted vault.")

    def save_vault(self, data):
        key = self.get_key()
        f = Fernet(key)

        json_data = json.dumps(data).encode()
        encrypted_data = f.encrypt(json_data)

        ensure_config_dir()
        with open(self.vault_path, "wb") as file:
            file.write(encrypted_data)
