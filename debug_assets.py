import paramiko

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

app_dir = 'domains/dimgrey-gaur-408933.hostingersite.com/myevent'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    commands = [
        f'ls -ld {app_dir}/public/storage',
        f'ls -F {app_dir}/storage/app/public',
        f'ls -F {app_dir}/storage/app/public/photos/1/products',
        f'ls -F {app_dir}/public/css',
        f'ls -F {app_dir}/public/js'
    ]
    
    for cmd in commands:
        print(f'Running: {cmd}')
        stdin, stdout, stderr = ssh.exec_command(cmd)
        exit_status = stdout.channel.recv_exit_status()
        print('STDOUT:', stdout.read().decode())
        print('STDERR:', stderr.read().decode()https://honeydew-penguin-243928.hostingersite.com/#Gslider)
        
    ssh.close()
except Exception as e:
    print('Error:', e)
