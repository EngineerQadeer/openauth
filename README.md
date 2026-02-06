# OpenAuth CLI

A universal, command-line-based Google Authenticator alternative written in Python.

## Features
- 🔐 **Secure**: AES-256 encryption for your local vault.
- ☁️ **Cloud Sync**: Backup and restore encrypted vaults via Google Drive.
- 📦 **Portable**: Works on Windows, Linux, macOS, and Android (Termux).
- 🧩 **Standard**: Compatible with RFC 6238 TOTP (Google Authenticator).

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/abdulqadeer/open-auth-cli.git
   cd open-auth-cli
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Local Commands

- **Add an account**:
  ```bash
  python open_auth.py add --issuer Google --user me@gmail.com --secret JBSWY3DPEHPK3PXP
  ```

- **List accounts**:
  ```bash
  python open_auth.py list
  ```

- **Get a code**:
  ```bash
  python open_auth.py get Google
  ```

- **Delete an account**:
  ```bash
  python open_auth.py delete Google
  ```

### Cloud Sync Setup

To use the `backup` and `restore` features, you need to set up Google Drive API access:

1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a new project.
3. Enable the **Google Drive API**.
4. Create credentials (OAuth 2.0 Client ID) for a **Desktop App**.
5. Download the JSON file, rename it to `client_secrets.json`, and place it in this folder.

- **Backup**:
  ```bash
  python open_auth.py backup
  ```

- **Restore**:
  ```bash
  python open_auth.py restore
  ```

## Security
- Your secrets are encrypted with a key derived from your master password using PBKDF2 and AES (Fernet).
- Only the *encrypted* vault is uploaded to Google Drive. Google cannot read your secrets.
