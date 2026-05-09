import paramiko

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    sftp = ssh.open_sftp()
    base = 'domains/dimgrey-gaur-408933.hostingersite.com'
    sftp.put(r'd:\gadiwala\Furniture-Shop\database\gadiwallaDB.sql', base + '/gadiwallaDB.sql')
    sftp.close()
    
    # Import
    cmd = f'cd {base} && mysql -u u276796116_myevent -p"Myevent1@1234" u276796116_myevent < gadiwallaDB.sql'
    print(f'Running: {cmd}')
    stdin, stdout, stderr = ssh.exec_command(cmd)
    exit_status = stdout.channel.recv_exit_status()
    print('STDOUT:', stdout.read().decode())
    print('STDERR:', stderr.read().decode())
    
    ssh.close()
    print('DB Re-import completed.')
except Exception as e:
    print('Error:', e)
