import paramiko

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    # 1. Count products
    stdin, stdout, stderr = ssh.exec_command('mysql -u u276796116_myevent -p"Myevent1@1234" u276796116_myevent -e "SELECT COUNT(*) FROM products;"')
    print('Products Count:', stdout.read().decode())
    
    # 2. Count categories
    stdin, stdout, stderr = ssh.exec_command('mysql -u u276796116_myevent -p"Myevent1@1234" u276796116_myevent -e "SELECT COUNT(*) FROM categories;"')
    print('Categories Count:', stdout.read().decode())
    
    # 3. List categories
    stdin, stdout, stderr = ssh.exec_command('mysql -u u276796116_myevent -p"Myevent1@1234" u276796116_myevent -e "SELECT id, title FROM categories;"')
    print('Categories List:', stdout.read().decode())
    
    ssh.close()
except Exception as e:
    print('Error:', e)
