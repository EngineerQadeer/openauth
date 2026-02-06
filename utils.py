import os
import sys
import platform
from pathlib import Path

APP_NAME = "open-auth"

def get_config_dir():
    """
    Returns the configuration directory based on the OS.
    Windows: %APPDATA%\open-auth\
    Linux/macOS: ~/.config/open-auth/
    Termux: /data/data/com.termux/files/home/.open-auth/
    """
    if "ANDROID_DATA" in os.environ:
        # Termux
        return Path(os.environ["HOME"]) / ".open-auth"
    elif platform.system() == "Windows":
        return Path(os.environ["APPDATA"]) / APP_NAME
    else:
        # Linux / macOS
        return Path.home() / ".config" / APP_NAME

def get_vault_path():
    return get_config_dir() / "vault.enc"

def ensure_config_dir():
    config_dir = get_config_dir()
    if not config_dir.exists():
        config_dir.mkdir(parents=True, exist_ok=True)
    return config_dir
