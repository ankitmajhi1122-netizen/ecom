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
    
    # Update .env to use metro1 credentials
    commands = [
        f'sed -i "s/DB_DATABASE=.*/DB_DATABASE=u276796116_myevent/" {base}/gadiwalla/.env',
        f'sed -i "s/DB_USERNAME=.*/DB_USERNAME=u276796116_myevent/" {base}/gadiwalla/.env',
        f'sed -i "s/DB_PASSWORD=.*/DB_PASSWORD=Myevent1@1234/" {base}/gadiwalla/.env',
        f'cd {base}/gadiwalla && /opt/alt/php82/usr/bin/php artisan config:cache',
        # Clean import: SET FOREIGN_KEY_CHECKS = 0; inside the same mysql session
        f'cd {base} && mysql -u u276796116_myevent -p"Myevent1@1234" u276796116_myevent -e "SET FOREIGN_KEY_CHECKS = 0; SOURCE gadiwallaDB.sql; SET FOREIGN_KEY_CHECKS = 1;"'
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
    print('Final deployment completed.')
except Exception as e:
    print('Error:', e)
