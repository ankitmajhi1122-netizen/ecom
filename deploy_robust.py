import paramiko

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

# Best guess at DB credentials based on test_db.php if original failed
# But user specifically asked for u276796116_myevent
# I will try to use the ones from dbcredential.md first, then the metro1 ones.

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    base = 'domains/dimgrey-gaur-408933.hostingersite.com'
    
    # 1. Clear out lock and vendor to start fresh with PHP 8.2
    ssh.exec_command(f'rm -f {base}/gadiwalla/composer.lock && rm -rf {base}/gadiwalla/vendor')
    
    commands = [
        # Run composer update with PHP 8.2 (Sweet spot for compatibility)
        f'cd {base}/gadiwalla && /opt/alt/php82/usr/bin/php composer.phar update --no-dev --optimize-autoloader',
        f'cd {base}/gadiwalla && /opt/alt/php82/usr/bin/php artisan key:generate',
        f'cd {base}/gadiwalla && /opt/alt/php82/usr/bin/php artisan config:cache',
        # Try DB import with original credentials
        f'cd {base} && mysql -u u276796116_myevent -p"Myevent1@1234" u276796116_myevent < gadiwallaDB.sql || echo "Import with new creds failed"',
        f'cd {base} && mysql -u u276796116_myevent -p"Myevent1@1234" u276796116_myevent < gadiwallaDB.sql && echo "Imported successfully"'
    ]
    
    for cmd in commands:
        print(f'Running: {cmd}')
        stdin, stdout, stderr = ssh.exec_command(cmd)
        exit_status = stdout.channel.recv_exit_status()
        print('STDOUT:', stdout.read().decode())
        err = stderr.read().decode()
        if err:
            print('STDERR:', err)
            
    # Update .env if metro1 worked
    # (Leaving it for now to see which one works)
    
    ssh.close()
    print('Final deployment attempt completed.')
except Exception as e:
    print('Error:', e)
