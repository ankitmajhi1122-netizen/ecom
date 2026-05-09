import paramiko

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

# The path from the error message
app_dir = 'domains/dimgrey-gaur-408933.hostingersite.com/myevent'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    print(f'Checking directory: {app_dir}')
    
    # List of directories to create
    storage_dirs = [
        f'{app_dir}/storage/app/public',
        f'{app_dir}/storage/framework/cache/data',
        f'{app_dir}/storage/framework/sessions',
        f'{app_dir}/storage/framework/views',
        f'{app_dir}/storage/logs',
        f'{app_dir}/bootstrap/cache'
    ]
    
    commands = []
    for directory in storage_dirs:
        commands.append(f'mkdir -p {directory}')
    
    # Add permission and cache clear commands
    commands.extend([
        f'chmod -R 775 {app_dir}/storage',
        f'chmod -R 775 {app_dir}/bootstrap/cache',
        f'cd {app_dir} && /opt/alt/php81/usr/bin/php artisan config:clear',
        f'cd {app_dir} && /opt/alt/php81/usr/bin/php artisan cache:clear',
        f'cd {app_dir} && /opt/alt/php81/usr/bin/php artisan view:clear'
    ])
    
    for cmd in commands:
        print(f'Running: {cmd}')
        stdin, stdout, stderr = ssh.exec_command(cmd)
        exit_status = stdout.channel.recv_exit_status()
        
        out = stdout.read().decode()
        err = stderr.read().decode()
        
        if out:
            print('STDOUT:', out)
        if err:
            print('STDERR:', err)
            
    ssh.close()
    print('Storage fix completed successfully.')
except Exception as e:
    print('Error:', e)
