# OpenAuth CLI

A universal, command line based Google Authenticator alternative written in Python.

## Features
-  **Secure**: AES-256 encryption for your local vault.
-  **Cloud Sync**: Backup and restore encrypted vaults via Google Drive.
-  **Portable**: Works on Windows, Linux, macOS, and Android (Termux).
-  **Standard**: Compatible with RFC 6238 TOTP (Google Authenticator).
# openauth CLI TOTP Authenticator

A lightweight, cross platform **command line TOTP (Time based One Time Password) authenticator** built as an alternative to Google Authenticator. Works seamlessly on both **desktop terminals** and **Android (Termux)**.

## Why I Built This
I wanted a fast, minimal, terminal native MFA tool that doesn't require opening a heavy mobile app and I wanted to understand how TOTP based authentication works under the hood.

## Features
- Generates standard **TOTP 6 digit codes** compatible with Google Authenticator / standard 2FA flows
- Runs smoothly in **Linux / Windows / macOS** and **Termux (Android)**
- Lightweight CLI workflow for quick access to authentication codes
- Easy to inspect, extend, and integrate into personal security workflows

## Security Concepts Applied
- Time based One Time Password (**TOTP**) generation
- Secret key handling and MFA workflow basics
- Terminal first security tooling

## Usage

```bash
git clone https://github.com/EngineerQadeer/openauth.git
cd openauth
# run command here
Future Improvements
Encrypted local vault for stored secrets (passphrase-protected)
Copy-to-clipboard support for generated codes
QR code import/export support

Author
Engineer Qadeer, Focused on Cybersecurity & Security Automation
LinkedIn: https://www.linkedin.com/in/engineerqadeer
