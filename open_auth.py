import click
import getpass
import os
from storage import VaultManager, SessionManager
from auth_core import generate_totp
from datetime import datetime

@click.group()
def cli():
    """OpenAuth CLI - A secure, command-line based authenticator."""
    pass

def get_vault_manager():
    """Returns a VaultManager, using cached session or prompting for password."""
    session_mgr = SessionManager()
    key = session_mgr.load_session()
    
    if key:
        return VaultManager(key=key)
    
    # No session, prompt for password
    if "OPENAUTH_PASSWORD" in os.environ:
        password = os.environ["OPENAUTH_PASSWORD"]
    else:
        password = getpass.getpass("Enter Master Password: ")
        
    vm = VaultManager(password=password)
    # Validate password by trying to derive key (and potentially load vault later)
    # We save the session immediately after successful key derivation
    session_mgr.save_session(vm.get_key())
    return vm

@cli.command()
@click.option('--issuer', prompt='Issuer (e.g. Google)', help='The service name.')
@click.option('--user', prompt='User (e.g. email)', help='The account username/email.')
@click.option('--secret', prompt='Secret Key', help='The TOTP secret key.')
def add(issuer, user, secret):
    """Add a new account."""
    try:
        vault_manager = get_vault_manager()
        data = vault_manager.load_vault()
        
        # Check for duplicates
        for account in data['accounts']:
            if account['issuer'] == issuer and account['user'] == user:
                click.echo("Account already exists!")
                return

        new_account = {
            "issuer": issuer,
            "user": user,
            "secret": secret.replace(" ", "").upper(), # Normalize secret
            "type": "TOTP",
            "added": datetime.now().isoformat()
        }
        
        data['accounts'].append(new_account)
        vault_manager.save_vault(data)
        click.echo(f"Account added: {issuer} ({user})")
        
    except Exception as e:
        click.echo(f"Error: {e}")

@cli.command()
def list():
    """List all saved accounts."""
    try:
        vault_manager = get_vault_manager()
        data = vault_manager.load_vault()
        
        if not data['accounts']:
            click.echo("No accounts found.")
            return

        click.echo(f"{'Issuer':<20} {'User':<30} {'Type':<10}")
        click.echo("-" * 60)
        for account in data['accounts']:
            click.echo(f"{account['issuer']:<20} {account['user']:<30} {account['type']:<10}")
            
    except Exception as e:
        click.echo(f"Error: {e}")

@cli.command()
@click.argument('issuer')
def get(issuer):
    """Get the current OTP for an account."""
    try:
        vault_manager = get_vault_manager()
        data = vault_manager.load_vault()
        
        found = False
        for account in data['accounts']:
            if account['issuer'].lower() == issuer.lower():
                otp = generate_totp(account['secret'])
                click.echo(f"Code for {account['issuer']} ({account['user']}): {otp}")
                found = True
        
        if not found:
            click.echo(f"No account found for issuer: {issuer}")
            
    except Exception as e:
        click.echo(f"Error: {e}")

@cli.command()
@click.argument('issuer')
def delete(issuer):
    """Delete an account."""
    try:
        vault_manager = get_vault_manager()
        data = vault_manager.load_vault()
        
        initial_count = len(data['accounts'])
        data['accounts'] = [acc for acc in data['accounts'] if acc['issuer'].lower() != issuer.lower()]
        
        if len(data['accounts']) < initial_count:
            vault_manager.save_vault(data)
            click.echo(f"Account(s) for {issuer} deleted.")
        else:
            click.echo(f"No account found for issuer: {issuer}")
            
    except Exception as e:
        click.echo(f"Error: {e}")

@cli.command()
def lock():
    """Lock the vault manually (clear session)."""
    SessionManager().clear_session()
    click.echo("Vault locked.")

@cli.command()
def backup():
    """Backup encrypted vault to Google Drive."""
    try:
        get_vault_manager() # Ensure authenticated
        from cloud_sync import DriveSync
        syncer = DriveSync()
        syncer.upload_vault()
    except Exception as e:
        click.echo(f"Error: {e}")

@cli.command()
def restore():
    """Restore encrypted vault from Google Drive."""
    try:
        from cloud_sync import DriveSync
        syncer = DriveSync()
        syncer.download_vault()
    except Exception as e:
        click.echo(f"Error: {e}")


@cli.command()
def scan():
    """Scan a QR code from an image file to add an account."""
    try:
        from qr_scanner import scan_qr_code, parse_otpauth_uri
    except ImportError:
        click.echo("Error: opencv-python is not installed. Please install it to use this feature.")
        return

    image_path = click.prompt("Enter the path to the QR code image", type=click.Path(exists=True))
    
    uri = scan_qr_code(image_path)
    
    if not uri:
        click.echo("Could not read QR code from image.")
        return

    issuer, user, secret = parse_otpauth_uri(uri)
    
    if not secret:
        click.echo("Could not parse account details from QR code.")
        return
        
    click.echo(f"Found Account: {issuer} ({user})")
    if not click.confirm("Do you want to add this account?"):
        return

    try:
        vault_manager = get_vault_manager()
        data = vault_manager.load_vault()
        
        # Check for duplicates
        for account in data['accounts']:
            if account['issuer'] == issuer and account['user'] == user:
                click.echo("Account already exists!")
                return

        new_account = {
            "issuer": issuer,
            "user": user,
            "secret": secret.replace(" ", "").upper(), # Normalize secret
            "type": "TOTP",
            "added": datetime.now().isoformat()
        }
        
        data['accounts'].append(new_account)
        vault_manager.save_vault(data)
        click.echo(f"Account added: {issuer} ({user})")
        
    except Exception as e:
        click.echo(f"Error: {e}")

@cli.command()
def backup_local():
    """Backup vault to a local directory."""
    try:
        get_vault_manager() # Ensure authenticated
        from local_sync import LocalSync
        target_dir = click.prompt("Enter path to backup folder", type=click.Path())
        LocalSync().backup_to_folder(target_dir)
    except Exception as e:
        click.echo(f"Error: {e}")

@cli.command()
def restore_local():
    """Restore vault from a local directory."""
    try:
        from local_sync import LocalSync
        source_dir = click.prompt("Enter path to backup folder", type=click.Path(exists=True))
        LocalSync().restore_from_folder(source_dir)
    except Exception as e:
        click.echo(f"Error: {e}")

if __name__ == '__main__':
    cli()
