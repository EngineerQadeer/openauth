import click
import os
import sys
from open_auth import add, list, get, delete, backup, restore, lock, get_vault_manager
from storage import SessionManager

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    header = """
    ============================================================
       ____                   _         _   _     
      / __ \                 / \       | | | |    
     | |  | |_ __   ___ _ __/ _ \ _   _| |_| |__  
     | |  | | '_ \ / _ \ '_/ ___ \ | | | __| '_ \ 
     | |__| | |_) |  __/ |/ /   \ \ |_| | |_| | | |
      \____/| .__/ \___|_/_/     \_\__,_|\__|_| |_|
            | |                                   
            |_|            CLI Authenticator      
    ============================================================
    Made with Love by Engineer Qadeer
    GitHub: https://github.com/abdulqadeer
    LinkedIn: https://linkedin.com/in/abdulqadeer
    ============================================================
    """
    click.secho(header, fg='cyan', bold=True)

def interactive_menu():
    while True:
        clear_screen()
        print_header()
        
        # Check lock status
        session_mgr = SessionManager()
        is_unlocked = session_mgr.load_session() is not None
        status = "UNLOCKED" if is_unlocked else "LOCKED"
        status_color = "green" if is_unlocked else "red"
        
        click.secho(f"Status: {status}\n", fg=status_color, bold=True)
        
        click.echo("1. Add Account")
        click.echo("2. List Accounts")
        click.echo("3. Get Code")
        click.echo("4. Delete Account")
        click.echo("5. Backup to Cloud")
        click.echo("6. Restore from Cloud")
        click.echo("7. Lock Vault")
        click.echo("8. Scan QR Code from Image")
        click.echo("9. Backup to Local Folder")
        click.echo("10. Restore from Local Folder")
        click.echo("0. Exit")
        
        choice = click.prompt("\nSelect an option", type=str, default="0")
        
        if choice == '1':
            issuer = click.prompt("Issuer (e.g. Google)")
            user = click.prompt("User (e.g. email)")
            secret = click.prompt("Secret Key")
            try:
                # Invoke the click command function directly
                ctx = add.make_context('add', [f'--issuer={issuer}', f'--user={user}', f'--secret={secret}'])
                add.invoke(ctx)
            except Exception as e:
                click.echo(f"Error: {e}")
            click.pause()
            
        elif choice == '2':
            try:
                ctx = list.make_context('list', [])
                list.invoke(ctx)
            except Exception as e:
                click.echo(f"Error: {e}")
            click.pause()
            
        elif choice == '3':
            issuer = click.prompt("Enter Issuer Name to Search")
            try:
                ctx = get.make_context('get', [issuer])
                get.invoke(ctx)
            except Exception as e:
                click.echo(f"Error: {e}")
            click.pause()
            
        elif choice == '4':
            issuer = click.prompt("Enter Issuer Name to Delete")
            if click.confirm(f"Are you sure you want to delete {issuer}?"):
                try:
                    ctx = delete.make_context('delete', [issuer])
                    delete.invoke(ctx)
                except Exception as e:
                    click.echo(f"Error: {e}")
            click.pause()
            
        elif choice == '5':
            try:
                ctx = backup.make_context('backup', [])
                backup.invoke(ctx)
            except Exception as e:
                click.echo(f"Error: {e}")
            click.pause()
            
        elif choice == '6':
            if click.confirm("This will overwrite your local vault. Continue?"):
                try:
                    ctx = restore.make_context('restore', [])
                    restore.invoke(ctx)
                except Exception as e:
                    click.echo(f"Error: {e}")
            click.pause()
            
        elif choice == '7':
            try:
                ctx = lock.make_context('lock', [])
                lock.invoke(ctx)
            except Exception as e:
                click.echo(f"Error: {e}")
            click.pause()

        elif choice == '8':
            try:
                from open_auth import scan
                ctx = scan.make_context('scan', [])
                scan.invoke(ctx)
            except Exception as e:
                click.echo(f"Error: {e}")
            click.pause()

        elif choice == '9':
            try:
                from open_auth import backup_local
                ctx = backup_local.make_context('backup_local', [])
                backup_local.invoke(ctx)
            except Exception as e:
                click.echo(f"Error: {e}")
            click.pause()

        elif choice == '10':
            if click.confirm("This will overwrite your local vault. Continue?"):
                try:
                    from open_auth import restore_local
                    ctx = restore_local.make_context('restore_local', [])
                    restore_local.invoke(ctx)
                except Exception as e:
                    click.echo(f"Error: {e}")
            click.pause()
            
        elif choice == '0':
            click.echo("Goodbye!")
            sys.exit()
        else:
            click.echo("Invalid choice!")
            click.pause()

if __name__ == "__main__":
    try:
        interactive_menu()
    except KeyboardInterrupt:
        click.echo("\nGoodbye!")
        sys.exit()
