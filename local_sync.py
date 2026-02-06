import shutil
import click
from utils import get_vault_path
from datetime import datetime
import os
import glob

class LocalSync:
    def __init__(self):
        self.vault_path = get_vault_path()

    def backup_to_folder(self, target_folder):
        if not self.vault_path.exists():
            click.echo("No vault found to backup.")
            return

        if not os.path.exists(target_folder):
            try:
                os.makedirs(target_folder)
            except Exception as e:
                click.echo(f"Error creating folder: {e}")
                return

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_name = f"vault_backup_{timestamp}.enc"
        backup_salt_name = f"vault_backup_{timestamp}.salt"
        
        target_path = os.path.join(target_folder, backup_name)
        target_salt_path = os.path.join(target_folder, backup_salt_name)
        
        try:
            shutil.copy2(self.vault_path, target_path)
            
            # Backup salt if it exists
            salt_path = self.vault_path.parent / "vault.salt"
            if salt_path.exists():
                shutil.copy2(salt_path, target_salt_path)
                click.echo(f"Backup created at: {target_path} (with salt)")
            else:
                click.echo(f"Backup created at: {target_path} (WARNING: No salt file found!)")
                
        except Exception as e:
            click.echo(f"Error copying file: {e}")

    def restore_from_folder(self, source_folder):
        if not os.path.exists(source_folder):
            click.echo("Folder not found.")
            return

        # Find all .enc files
        files = glob.glob(os.path.join(source_folder, "*.enc"))
        if not files:
            click.echo("No backup files found in that folder.")
            return

        # Sort by modification time, newest first
        files.sort(key=os.path.getmtime, reverse=True)

        click.echo("Available backups:")
        for i, f in enumerate(files[:5]):
            click.echo(f"{i+1}. {os.path.basename(f)}")

        choice = click.prompt("Select backup to restore", type=int, default=1)
        if 1 <= choice <= len(files):
            selected_file = files[choice-1]
            try:
                # Restore vault
                shutil.copy2(selected_file, self.vault_path)
                
                # Try to restore corresponding salt
                # Expected salt filename is the same as .enc but with .salt
                selected_salt = selected_file[:-4] + ".salt"
                
                if os.path.exists(selected_salt):
                    salt_path = self.vault_path.parent / "vault.salt"
                    shutil.copy2(selected_salt, salt_path)
                    click.echo(f"Vault and salt restored from: {selected_file}")
                else:
                    click.echo(f"Vault restored from: {selected_file}")
                    click.echo("WARNING: Corresponding salt file not found. Decryption may fail.")
                    
            except Exception as e:
                click.echo(f"Error restoring file: {e}")
        else:
            click.echo("Invalid selection.")
