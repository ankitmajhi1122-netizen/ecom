import paramiko

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

app_dir = 'domains/dimgrey-gaur-408933.hostingersite.com/myevent'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    print('Fixing permissions on public subfolders...')
    subfolders = ['frontend', 'backend', 'vendor', 'css', 'js', 'images']
    for folder in subfolders:
        ssh.exec_command(f'chmod -R 755 {app_dir}/public/{folder}')
    
    # Also fix public/storage symlink target just in case
    ssh.exec_command(f'chmod -R 755 {app_dir}/storage/app/public')
    
    print('Unzipping fixed assets again...')
    # We need to re-upload it if it was deleted
    sftp = ssh.open_sftp()
    sftp.put(r'd:\myeventfactory\public_assets_fixed.zip', f'{app_dir}/public_assets_fixed.zip')
    sftp.close()
    
    commands = [
        f'cd {app_dir}/public && unzip -o ../public_assets_fixed.zip',
        f'rm {app_dir}/public_assets_fixed.zip'
    ]
    
    for cmd in commands:
        print(f'Running: {cmd}')
        stdin, stdout, stderr = ssh.exec_command(cmd)
        exit_status = stdout.channel.recv_exit_status()
        # No need to print all STDOUT as it's huge, just check for errors
        err = stderr.read().decode()
        if err:
            print('STDERR:', err)
            
    ssh.close()
    print('Public assets permission fix and unzip completed.')
except Exception as e:
    print('Error:', e)
