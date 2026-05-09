import paramiko

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    # 1. Run migrate:fresh
    base = 'domains/dimgrey-gaur-408933.hostingersite.com'
    stdin, stdout, stderr = ssh.exec_command(f'cd {base} && /opt/alt/php82/usr/bin/php artisan migrate:fresh')
    print('Migrate Fresh STDOUT:', stdout.read().decode())
    print('Migrate Fresh STDERR:', stderr.read().decode())
    
    # 2. Check tables
    stdin, stdout, stderr = ssh.exec_command('mysql -u u276796116_myevent -p"Myevent1@1234" u276796116_myevent -e "SHOW TABLES;"')
    print('Tables STDOUT:', stdout.read().decode())
    
    ssh.close()
except Exception as e:
    print('Error:', e)
