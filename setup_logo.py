import paramiko

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

app_dir = 'domains/dimgrey-gaur-408933.hostingersite.com/myevent'
local_logo = r'C:\Users\pr818\.gemini\antigravity\brain\982e37f1-a4e2-46d3-9ac3-3df66e6419cf\myevent_logo_1778285794775.png'
remote_logo = f'{app_dir}/storage/app/public/photos/1/myevent_logo.png'
logo_db_path = '/storage/photos/1/myevent_logo.png'

db_user = 'u276796116_myevent'
db_pass = 'Myevent1@1234'
db_name = 'u276796116_myevent'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    print('Uploading new logo...')
    sftp = ssh.open_sftp()
    sftp.put(local_logo, remote_logo)
    sftp.close()
    
    print('Updating database settings...')
    query = f"UPDATE settings SET logo = '{logo_db_path}' LIMIT 1;"
    # Double escape backticks for shell
    cmd = f'mysql -u {db_user} -p"{db_pass}" {db_name} -e "{query}"'
    stdin, stdout, stderr = ssh.exec_command(cmd)
    exit_status = stdout.channel.recv_exit_status()
    
    if exit_status == 0:
        print('Database updated successfully.')
    else:
        print('Error updating database:', stderr.read().decode())
        
    # Also update any other logo references if needed
    ssh.exec_command(f'cd {app_dir} && /opt/alt/php81/usr/bin/php artisan config:cache')
    
    ssh.close()
    print('Logo setup completed.')
except Exception as e:
    print('Error:', e)
