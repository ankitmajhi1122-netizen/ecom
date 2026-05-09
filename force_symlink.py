import paramiko
import time

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    base = 'domains/dimgrey-gaur-408933.hostingersite.com/gadiwalla'
    
    # 1. Update APP_URL in .env
    print('Updating .env...')
    ssh.exec_command(f"echo 'APP_URL=https://dimgrey-gaur-408933.hostingersite.com' >> {base}/.env")
    
    # 2. Delete existing directory
    print('Deleting public/storage directory...')
    ssh.exec_command(f"rm -rf {base}/public/storage")
    time.sleep(2)
    
    # 3. Create symlink
    print('Creating symlink...')
    abs_target = f"/home/u276796116/{base}/storage/app/public"
    abs_link = f"/home/u276796116/{base}/public/storage"
    stdin, stdout, stderr = ssh.exec_command(f"ln -s {abs_target} {abs_link}")
    err = stderr.read().decode()
    if err: print('Symlink Error:', err)
    
    # 4. Verify
    print('Verifying symlink:')
    stdin, stdout, stderr = ssh.exec_command(f"ls -ld {base}/public/storage")
    print(stdout.read().decode())
    
    print('Verifying APP_URL:')
    stdin, stdout, stderr = ssh.exec_command(f"grep APP_URL {base}/.env")
    print(stdout.read().decode())
    
    # 5. Clear cache
    print('Clearing cache...')
    ssh.exec_command(f"cd {base} && /opt/alt/php82/usr/bin/php artisan config:cache")
    
    ssh.close()
    print('Done.')
except Exception as e:
    print('Error:', e)
