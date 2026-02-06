
from cloud_sync import DriveSync

def list_drive_files():
    syncer = DriveSync()
    if not syncer.authenticate():
        print("Authentication failed")
        return

    folder_id = syncer._get_folder_id()
    print(f"Folder ID: {folder_id}")
    
    file_list = syncer.drive.ListFile({'q': f"'{folder_id}' in parents and trashed=false"}).GetList()
    
    print("\nFiles in 'OpenAuth Backups':")
    found_salt = False
    for f in file_list:
        print(f" - {f['title']} (ID: {f['id']})")
        if f['title'] == 'vault.salt':
            found_salt = True
            
    if found_salt:
        print("\nSUCCESS: 'vault.salt' found in backup!")
    else:
        print("\nWARNING: 'vault.salt' NOT found in backup.")

if __name__ == "__main__":
    list_drive_files()
