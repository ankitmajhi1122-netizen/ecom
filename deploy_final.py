import paramiko

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    base = 'domains/dimgrey-gaur-408933.hostingersite.com'
    
    commands = [
        # Download composer.phar
        f'cd {base}/gadiwalla && curl -sS https://getcomposer.org/installer | /opt/alt/php81/usr/bin/php',
        # Run composer install with PHP 8.1 (which satisfies the < 8.3 requirement)
        f'cd {base}/gadiwalla && /opt/alt/php81/usr/bin/php composer.phar install --no-dev --optimize-autoloader',
        f'cd {base}/gadiwalla && /opt/alt/php81/usr/bin/php artisan key:generate',
        f'cd {base}/gadiwalla && /opt/alt/php81/usr/bin/php artisan config:cache',
        # Fix .env quotes
        f'sed -i \"s/=\\\"/=/g\" {base}/gadiwalla/.env',
        f'sed -i \"s/\\\"$//g\" {base}/gadiwalla/.env',
        # Try DB import again
        f'cd {base} && mysql -u u276796116_myevent -pMyevent1@1234 u276796116_myevent < gadiwallaDB.sql'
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
    print('Final deployment attempt completed.')
except Exception as e:
    print('Error:', e)
