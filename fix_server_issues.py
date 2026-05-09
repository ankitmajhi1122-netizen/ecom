import paramiko

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    base = 'domains/dimgrey-gaur-408933.hostingersite.com/gadiwalla'
    
    # 1. Update .env
    print('Updating .env...')
    ssh.exec_command(f"sed -i 's|APP_URL=.*|APP_URL=https://dimgrey-gaur-408933.hostingersite.com|' {base}/.env")
    ssh.exec_command(f"grep -q 'APP_URL=' {base}/.env || echo 'APP_URL=https://dimgrey-gaur-408933.hostingersite.com' >> {base}/.env")
    
    # 2. Fix symlink
    print('Fixing symlink...')
    ssh.exec_command(f'rm -rf {base}/public/storage')
    ssh.exec_command(f'ln -s {base}/storage/app/public {base}/public/storage')
    
    # 3. Clear cache
    print('Clearing cache...')
    stdin, stdout, stderr = ssh.exec_command(f'cd {base} && /opt/alt/php82/usr/bin/php artisan config:cache')
    print(stdout.read().decode())
    print(stderr.read().decode())
    
    ssh.close()
    print('Done.')
except Exception as e:
    print('Error:', e)
