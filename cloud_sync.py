from pydrive2.auth import GoogleAuth
from pydrive2.drive import GoogleDrive
from utils import get_vault_path
import os
import click

class DriveSync:
    def __init__(self):
        self.vault_path = get_vault_path()
        
    def authenticate(self):
        """Authenticates with Google Drive."""
        try:
            self.gauth = GoogleAuth()
            # Try to load saved credentials
            # We store creds in the same config dir as the vault
            creds_path = self.vault_path.parent / "mycreds.txt"
            
            if creds_path.exists():
                self.gauth.LoadCredentialsFile(str(creds_path))
            
            # Check if client_secrets.json exists and has valid data
            if os.path.exists('client_secrets.json'):
                import json
                with open('client_secrets.json', 'r') as f:
                    try:
                        data = json.load(f)
                        if data.get('installed', {}).get('client_id') == 'YOUR_CLIENT_ID_HERE':
                            click.echo("Error: Please update 'client_secrets.json' with your actual Google Cloud credentials.")
                            click.echo("See 'google_drive_setup.md' for instructions.")
                            return False
                    except:
                        pass
            else:
                 click.echo("Error: 'client_secrets.json' not found.")
                 click.echo("You need to create a Google Cloud Project to use this feature.")
                 click.echo("Please read 'google_drive_setup.md' for a step-by-step guide.")
                 return False

            if self.gauth.credentials is None:
                # Authenticate if they're not there
                print("Authenticating with Google...")
                try:
                    # Try to open browser automatically, enforcing port 8080
                    self.gauth.LocalWebserverAuth(port_numbers=[8080])
                except Exception:
                    # Fallback to printing the link
                    print("Browser authentication failed or not available.")
                    print("Please copy the link below, open it in your browser, and paste the code here:")
                    self.gauth.CommandLineAuth()
                    
            elif self.gauth.access_token_expired:
                # Refresh them if expired
                self.gauth.Refresh()
            else:
                # Initialize the saved creds
                self.gauth.Authorize()
                
            # Save the current credentials
            self.gauth.SaveCredentialsFile(str(creds_path))
            self.drive = GoogleDrive(self.gauth)
            return True
        except Exception as e:
            click.echo(f"Authentication Error: {e}")
            click.echo("Please ensure you have followed the steps in 'google_drive_setup.md'.")
            return False

    def _get_folder_id(self, folder_name="OpenAuth Backups"):
        # Check if folder exists
        file_list = self.drive.ListFile({'q': f"title='{folder_name}' and mimeType='application/vnd.google-apps.folder' and trashed=false"}).GetList()
        if file_list:
            return file_list[0]['id']
        else:
            # Create folder
            folder = self.drive.CreateFile({'title': folder_name, 'mimeType': 'application/vnd.google-apps.folder'})
            folder.Upload()
            return folder['id']

    def upload_vault(self):
        if not self.authenticate():
            return
            
        if not self.vault_path.exists():
            click.echo("Local vault not found. Nothing to backup.")
            return

        click.echo("Syncing to Google Drive...")
        folder_id = self._get_folder_id()
        
        # --- Upload Vault ---
        # Check if vault file already exists in cloud
        file_list = self.drive.ListFile({'q': f"title='vault.enc' and '{folder_id}' in parents and trashed=false"}).GetList()
        
        if file_list:
            file1 = file_list[0]
            file1.SetContentFile(str(self.vault_path))
            file1.Upload()
            click.echo("Vault (enc) updated in Google Drive.")
        else:
            file1 = self.drive.CreateFile({'title': 'vault.enc', 'parents': [{'id': folder_id}]})
            file1.SetContentFile(str(self.vault_path))
            file1.Upload()
            click.echo("Vault (enc) uploaded to Google Drive.")

        # --- Upload Salt ---
        salt_path = self.vault_path.parent / "vault.salt"
        if salt_path.exists():
            salt_list = self.drive.ListFile({'q': f"title='vault.salt' and '{folder_id}' in parents and trashed=false"}).GetList()
            
            if salt_list:
                file2 = salt_list[0]
                file2.SetContentFile(str(salt_path))
                file2.Upload()
                click.echo("Salt file updated in Google Drive.")
            else:
                file2 = self.drive.CreateFile({'title': 'vault.salt', 'parents': [{'id': folder_id}]})
                file2.SetContentFile(str(salt_path))
                file2.Upload()
                click.echo("Salt file uploaded to Google Drive.")
        else:
            click.echo("Warning: Local 'vault.salt' not found. Backup may be incomplete.")

    def download_vault(self):
        if not self.authenticate():
            return

        click.echo("Restoring from Google Drive...")
        folder_id = self._get_folder_id()
        
        # --- Restore Vault ---
        file_list = self.drive.ListFile({'q': f"title='vault.enc' and '{folder_id}' in parents and trashed=false"}).GetList()
        
        if file_list:
            file1 = file_list[0]
            file1.GetContentFile(str(self.vault_path))
            click.echo("Vault (enc) restored from Google Drive.")
        else:
            click.echo("No vault found in Google Drive.")
            return # No point looking for salt if no vault
            
        # --- Restore Salt ---
        salt_path = self.vault_path.parent / "vault.salt"
        salt_list = self.drive.ListFile({'q': f"title='vault.salt' and '{folder_id}' in parents and trashed=false"}).GetList()
        
        if salt_list:
            file2 = salt_list[0]
            file2.GetContentFile(str(salt_path))
            click.echo("Salt file restored from Google Drive.")
        else:
            click.echo("Warning: 'vault.salt' not found in Google Drive. Decryption might fail.")
