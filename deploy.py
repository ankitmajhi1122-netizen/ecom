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
        f'cd {base} && rm -rf gadiwalla public_html',
        f'cd {base} && mkdir gadiwalla',
        f'cd {base} && unzip -q -o app.zip -d gadiwalla/',
        f'cd {base}/gadiwalla && composer update --no-dev --optimize-autoloader',
        f'cd {base}/gadiwalla && php artisan key:generate',
        f'cd {base}/gadiwalla && php artisan config:cache',
        f'cd {base} && ln -s gadiwalla/public public_html',
        f'cd {base} && mysql -h localhost -u u276796116_myevent -p"Myevent1@1234" u276796116_myevent < gadiwallaDB.sql'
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
    print('Deployment and DB import completed.')
except Exception as e:
    print('Error:', e)
