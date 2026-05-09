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
    
    # Read the file around line 54
    print('--- index.php ---')
    stdin, stdout, stderr = ssh.exec_command(f'cat {base}/public/index.php | nl -ba | sed -n "45,65p"')
    print(stdout.read().decode())
    
    # Read last few log entries
    print('--- laravel.log ---')
    stdin, stdout, stderr = ssh.exec_command(f'tail -n 20 {base}/storage/logs/laravel.log')
    print(stdout.read().decode())
    
    ssh.close()
except Exception as e:
    print('Error:', e)
