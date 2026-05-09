import paramiko

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

app_dir = 'domains/dimgrey-gaur-408933.hostingersite.com/myevent'
url = 'https://dimgrey-gaur-408933.hostingersite.com'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    commands = [
        # 1. Fix APP_URL in .env
        f'grep -q "APP_URL=" {app_dir}/.env || echo "APP_URL={url}" >> {app_dir}/.env',
        f'sed -i "s|APP_URL=.*|APP_URL={url}|" {app_dir}/.env',
        
        # 2. Fix storage symlink
        f'rm -rf {app_dir}/public/storage',
        f'cd {app_dir}/public && ln -s ../storage/app/public storage',
        
        # 3. Create missing product image directories
        f'mkdir -p {app_dir}/storage/app/public/photos/1/products',
        
        # 4. Clear cache
        f'cd {app_dir} && /opt/alt/php81/usr/bin/php artisan config:cache'
    ]
    
    for cmd in commands:
        print(f'Running: {cmd}')
        stdin, stdout, stderr = ssh.exec_command(cmd)
        exit_status = stdout.channel.recv_exit_status()
        print('STDOUT:', stdout.read().decode())
        print('STDERR:', stderr.read().decode())
        
    ssh.close()
    print('APP_URL and Symlink fixed.')
except Exception as e:
    print('Error:', e)
