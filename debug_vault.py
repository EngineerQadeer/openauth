
import os
import json
import base64
from pathlib import Path
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from utils import get_vault_path

def debug_vault(password="mypassword"):
    vault_path = get_vault_path()
    salt_file = vault_path.parent / "vault.salt"
    
    print(f"Vault path: {vault_path}")
    print(f"Salt file: {salt_file}")

    if not vault_path.exists():
        print("Vault file likely does not exist.")
        return

    if not salt_file.exists():
        print("Salt file likely does not exist.")
        return

    with open(salt_file, "rb") as f:
        salt = f.read()

    print(f"Salt (hex): {salt.hex()}")
    
    # Replicate key derivation
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
    print(f"Derived Key (truncated): {key[:10]}...") 

    f = Fernet(key)

    with open(vault_path, "rb") as file:
        encrypted_data = file.read()
    
    print(f"Encrypted data length: {len(encrypted_data)}")

    try:
        decrypted_data = f.decrypt(encrypted_data)
        print("Decryption SUCCESS!")
        print(f"Decrypted data (first 50 chars): {decrypted_data[:50]}")
        data = json.loads(decrypted_data)
        print("JSON parse SUCCESS!")
        print(f"Accounts count: {len(data.get('accounts', []))}")
    except Exception as e:
        print(f"Decryption FAILED: {e}")

if __name__ == "__main__":
    debug_vault()
