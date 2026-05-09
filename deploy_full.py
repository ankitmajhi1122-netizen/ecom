import paramiko
import os

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

zip_path = r'd:\myeventfactory\myevent_app.zip'
remote_base = 'domains/dimgrey-gaur-408933.hostingersite.com'
remote_zip = f'{remote_base}/myevent_app.zip'
app_dir = f'{remote_base}/myevent'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    print('Uploading zip...')
    sftp = ssh.open_sftp()
    sftp.put(zip_path, remote_zip)
    sftp.close()
    
    print('Extracting zip and setting up...')
    commands = [
        # Remove old app dir and unzip
        f'rm -rf {app_dir}',
        f'mkdir -p {app_dir}',
        f'unzip -o {remote_zip} -d {app_dir}',
        f'rm {remote_zip}',
        
        # Setup symlink for public_html
        f'rm -rf {remote_base}/public_html',
        f'ln -s myevent/public {remote_base}/public_html',
        
        # Configure .env
        f'cd {app_dir} && cp .env.example .env' if not os.path.exists('.env') else 'echo .env exists',
        f'sed -i "s|APP_URL=.*|APP_URL=http://dimgrey-gaur-408933.hostingersite.com|" {app_dir}/.env',
        f'sed -i "s|DB_HOST=.*|DB_HOST=localhost|" {app_dir}/.env',
        f'sed -i "s|DB_DATABASE=.*|DB_DATABASE=u276796116_myevent|" {app_dir}/.env',
        f'sed -i "s|DB_USERNAME=.*|DB_USERNAME=u276796116_myevent|" {app_dir}/.env',
        f'sed -i "s|DB_PASSWORD=.*|DB_PASSWORD=\\\"Myevent1@1234\\\"|" {app_dir}/.env',
        
        # Install dependencies
        f'cd {app_dir} && /opt/alt/php81/usr/bin/php composer.phar install --no-dev --optimize-autoloader || curl -sS https://getcomposer.org/installer | /opt/alt/php81/usr/bin/php && /opt/alt/php81/usr/bin/php composer.phar install --no-dev --optimize-autoloader',
        
        # Artisan setup
        f'cd {app_dir} && /opt/alt/php81/usr/bin/php artisan key:generate',
        f'cd {app_dir} && /opt/alt/php81/usr/bin/php artisan storage:link',
        f'cd {app_dir} && /opt/alt/php81/usr/bin/php artisan config:cache',
        f'cd {app_dir} && /opt/alt/php81/usr/bin/php artisan route:cache',
        f'cd {app_dir} && /opt/alt/php81/usr/bin/php artisan view:cache',
        
        # Fix permissions
        f'chmod -R 775 {app_dir}/storage {app_dir}/bootstrap/cache'
    ]
    
    for cmd in commands:
        print(f'Running: {cmd}')
        stdin, stdout, stderr = ssh.exec_command(cmd)
        exit_status = stdout.channel.recv_exit_status()
        print('STDOUT:', stdout.read().decode())
        err = stderr.read().decode()
        if err:
            print('STDERR:', err)
            
    ssh.close()
    print('Deployment completed!')
except Exception as e:
    print('Error:', e)
