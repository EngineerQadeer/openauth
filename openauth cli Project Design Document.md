---

# **Project Design Document**

### **Project Title: OpenAuth CLI**

### **Goal:**

A universal, command-line-based Google Authenticator alternative written in Python — capable of generating TOTP/HOTP codes, storing them securely, and syncing encrypted data with Google Drive (and later, other clouds).

---

## **1\. Project Overview**

### **🔹 Problem**

Google Authenticator exists only as a **mobile app** — it lacks:

* A **desktop version**

* A **web version**

* A **backup/restore system** compatible across devices

Developers and power users want to manage OTPs directly from their terminal (Windows, Linux, macOS, or Android-Termux).

---

### **🔹 Solution**

Build a **command-line authenticator app** that:

* Works everywhere Python runs

* Stores secrets locally with AES encryption

* Syncs encrypted backups to Google Drive

* Uses official TOTP/HOTP standards (RFC 6238 & 4226\)

* Is open-source, minimal, and privacy-respecting

---

## **2\. Core Features**

| Feature | Description |
| ----- | ----- |
| 🔐 TOTP/HOTP generation | Generate one-time passwords for accounts (like Google, GitHub, AWS, etc.) |
| 🧩 Account management | Add, list, view, edit, and delete accounts |
| 🔑 AES encryption | Secure all stored secrets using a master password |
| ☁️ Cloud sync | Backup and restore encrypted vault via Google Drive |
| 📦 Cross-platform | Works on Windows, Linux, macOS, and Android (Termux) |
| 🧰 CLI-based | Entirely command-line — no GUI required |
| 🔄 Compatible | Codes match official Google Authenticator outputs |
| 🔒 Auto-lock | Vault locks after inactivity or on manual command |

---

## **3\. Technology Stack**

| Layer | Tool/Library | Description |
| :---- | :---- | :---- |
| Core Language | Python 3.x | Cross-platform scripting language |
| OTP Generation | `pyotp` | RFC-compliant TOTP/HOTP |
| Encryption | `cryptography` (Fernet or AES-GCM) | Local vault encryption |
| Cloud Sync | `pydrive2` | Google Drive API client |
| CLI Interface | `argparse` / `click` | User-friendly CLI commands |
| Data Format | JSON (encrypted) | Lightweight and portable |
| Packaging | `PyInstaller` | Optional binary packaging for offline use |

---

## **4\. System Architecture**

![][image1]  
---

## **📁 5\. Folder Structure**

open-auth-cli/  
├── open\_auth.py          \# CLI entry point  
├── auth\_core.py          \# TOTP/HOTP logic (pyotp)  
├── storage.py            \# Encrypted JSON handling  
├── cloud\_sync.py         \# Google Drive sync  
├── utils.py              \# Helper functions, logger, etc.  
├── requirements.txt      \# Dependencies  
├── README.md             \# Documentation  
└── LICENSE               \# Open-source license

---

## **🔐 6\. Data Design**

### **🔸 Vault File (Encrypted JSON)**

After encryption, file content is unreadable.  
 Decrypted structure:

{  
  "accounts": \[  
    {  
      "issuer": "Google",  
      "user": "abdul@gmail.com",  
      "secret": "JBSWY3DPEHPK3PXP",  
      "type": "TOTP",  
      "added": "2025-10-25T18:00:00"  
    },  
    {  
      "issuer": "GitHub",  
      "user": "abdul",  
      "secret": "KZXW6YTBOI======",  
      "type": "TOTP",  
      "added": "2025-10-25T18:05:00"  
    }  
  \]  
}

### **🔸 Encryption Flow**

1. User enters master password

2. Password → AES key (via PBKDF2 \+ salt)

3. JSON data → AES-encrypted file (e.g., `vault.enc`)

4. Encrypted vault stored in:

   * Windows: `%APPDATA%\open-auth\`

   * Linux/macOS: `~/.config/open-auth/`

   * Termux: `/data/data/com.termux/files/home/.open-auth/`

---

## **💻 7\. Command-Line Interface Design**

### **🔹 Commands Overview**

| Command | Description | Example |
| :---- | ----- | ----- |
| `add` | Add new account | `open-auth add --issuer GitHub --user abdul --secret JBSWY3DPEHPK3PXP` |
| `list` | List all saved accounts | `open-auth list` |
| `get` | Get current OTP for account | `open-auth get GitHub` |
| `delete` | Remove account | `open-auth delete GitHub` |
| `backup` | Backup to cloud | `open-auth backup --cloud google` |
| `restore` | Restore from cloud | `open-auth restore --cloud google` |
| `lock` | Lock the vault manually | `open-auth lock` |

---

## **8\. Development Phases**

### **Phase 1: Core CLI \+ Local Storage (Offline)**

**Goal:** Working local authenticator

* Implement CLI (`argparse`)

* Add/list/get/delete accounts

* Use AES encryption for local vault

* Store in config folder

🧪 **Milestone test:**  
 Run `open-auth add` → `open-auth list` → `open-auth get`

---

### **Phase 2: Google Drive Cloud Sync**

**Goal:** Secure backup and restore

* Use `pydrive2` for Google authentication

* Upload/download encrypted `vault.enc`

* Keep encryption local-only (Google never sees plaintext)

* Handle conflict detection & versioning

🧪 **Milestone test:**  
 Backup → delete local vault → restore → verify codes.

---

### **Phase 3: Auto-Lock \+ Password System**

**Goal:** Add protection and UX features

* Lock after 5 minutes idle

* Require master password to unlock

* Implement vault state (LOCKED/UNLOCKED)

* Store salt and nonce separately for safety

---

### **Phase 4: Packaging & Cross-Platform Testing**

**Goal:** Run anywhere easily

* Test on:

  * Windows \+ Git Bash

  * Ubuntu / Debian / Arch

  * macOS

  * Termux (Android)

* Create standalone binaries (optional) using:

  * `pyinstaller --onefile open_auth.py`

* Write installation instructions

---

### **Phase 5: Enhancements (Optional)**

* Multi-cloud support (Dropbox, OneDrive)

* Export/import QR codes (via `qrcode` lib)

* Time drift auto-adjustment

* Secure password vault integration (like gnome-keyring)

* Auto-update via GitHub releases

---

## **9\. Development Environment Setup**

### **🧩 Install Dependencies**

\# Install Python  
sudo apt install python3 python3-pip \-y

\# Clone repo  
git clone https://github.com/abdulqadeer/open-auth-cli.git  
cd open-auth-cli

\# Install dependencies  
pip install \-r requirements.txt

### **🧾 requirements.txt**

pyotp  
cryptography  
pydrive2  
click

---

## **10\. Security Principles**

* All secrets are stored **encrypted locally**.

* The encryption key is derived from the user's **master password**.

* Google Drive stores only **encrypted backups** (zero-knowledge).

* No telemetry, analytics, or remote tracking.

* All dependencies are open-source and auditable.

---

## **11\. Testing Strategy**

| Test Type | Description |
| :---- | :---- |
| Unit Tests | Check OTP generation, encryption/decryption |
| Integration Tests | Verify cloud upload/download |
| CLI Tests | Simulate user commands via `subprocess` |
| Compatibility | Test across OSes (Windows, macOS, Linux, Termux) |

---

## **12\. Deployment**

### **🧰 Option 1 — Run via Python**

python open\_auth.py add \--issuer GitHub \--user abdul \--secret JBSWY3DPEHPK3PXP

### **🧰 Option 2 — Binary Build**

pip install pyinstaller  
pyinstaller \--onefile open\_auth.py  
./dist/open\_auth add ...

---

## **13\. License**

* Open-source under **MIT or Apache 2.0** license.

* Users can freely use, modify, and redistribute.

---

## **14\. Future Extensions**

* 🔗 Sync between multiple PCs automatically

* 📱 Android GUI wrapper using Kivy

* 🌐 Web Dashboard (with same encrypted vault)

* 🧠 Integration with password managers (Bitwarden, KeePassXC)

* 🧾 Export/Import QR codes (backup to paper or image)

---

## **15\. Project Deliverables**

| Phase | Deliverable |
| ----- | ----- |
| 1 | Working local CLI tool with encryption |
| 2 | Google Drive sync with encrypted upload |
| 3 | Password \+ auto-lock system |
| 4 | Cross-platform release build |
| 5 | Documentation \+ GitHub release |

---

[image1]: <data:image/png;base64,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>