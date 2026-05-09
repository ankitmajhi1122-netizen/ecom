import paramiko
import os

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

app_dir = 'domains/dimgrey-gaur-408933.hostingersite.com/myevent'
local_logo = r'C:\Users\pr818\.gemini\antigravity\brain\982e37f1-a4e2-46d3-9ac3-3df66e6419cf\myevent_logo_transparent_1778286137307.png'
remote_logo = f'{app_dir}/storage/app/public/photos/1/myevent_logo_transparent.png'
logo_db_path = '/storage/photos/1/myevent_logo_transparent.png'

local_header = r'd:\myeventfactory\Furniture-Shop\resources\views\frontend\layouts\header.blade.php'
remote_header = f'{app_dir}/resources/views/frontend/layouts/header.blade.php'

db_user = 'u276796116_myevent'
db_pass = 'Myevent1@1234'
db_name = 'u276796116_myevent'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    # 1. Upload logo
    print('Uploading transparent logo...')
    sftp = ssh.open_sftp()
    sftp.put(local_logo, remote_logo)
    
    # 2. Upload updated header
    print('Uploading updated header.blade.php...')
    sftp.put(local_header, remote_header)
    sftp.close()
    
    # 3. Update database settings
    print('Updating database settings...')
    query = f"UPDATE settings SET logo = '{logo_db_path}' LIMIT 1;"
    cmd = f'mysql -u {db_user} -p"{db_pass}" {db_name} -e "{query}"'
    stdin, stdout, stderr = ssh.exec_command(cmd)
    exit_status = stdout.channel.recv_exit_status()
    
    # 4. Clear cache
    ssh.exec_command(f'cd {app_dir} && /opt/alt/php81/usr/bin/php artisan config:cache')
    ssh.exec_command(f'cd {app_dir} && /opt/alt/php81/usr/bin/php artisan view:clear')
    
    ssh.close()
    print('Transparent logo setup completed.')
except Exception as e:
    print('Error:', e)
