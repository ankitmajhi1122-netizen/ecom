import paramiko
import os

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

app_dir = 'domains/dimgrey-gaur-408933.hostingersite.com/myevent'
local_zip = r'd:\myeventfactory\public_assets_fixed.zip'
remote_zip = f'{app_dir}/public_assets_fixed.zip'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    print('Uploading public_assets_fixed.zip...')
    sftp = ssh.open_sftp()
    sftp.put(local_zip, remote_zip)
    sftp.close()
    
    print('Unzipping assets...')
    # Delete old folders first to avoid permission issues with overwriting
    # But wait, if we delete them we might lose something. Better just unzip -o.
    commands = [
        f'cd {app_dir}/public && unzip -o ../public_assets_fixed.zip',
        f'rm {remote_zip}'
    ]
    
    for cmd in commands:
        print(f'Running: {cmd}')
        stdin, stdout, stderr = ssh.exec_command(cmd)
        exit_status = stdout.channel.recv_exit_status()
        print('STDOUT:', stdout.read().decode())
        print('STDERR:', stderr.read().decode())
        
    ssh.close()
    print('Public assets updated successfully.')
except Exception as e:
    print('Error:', e)
