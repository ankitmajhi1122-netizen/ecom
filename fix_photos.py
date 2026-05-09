import paramiko

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

db_user = 'u276796116_myevent'
db_pass = 'Myevent1@1234'
db_name = 'u276796116_myevent'

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    def run_sql(query):
        # Escape backticks for bash
        query_escaped = query.replace('`', '\\`').replace('"', '\\"')
        cmd = f'mysql -u {db_user} -p"{db_pass}" {db_name} -e "{query_escaped}"'
        stdin, stdout, stderr = ssh.exec_command(cmd)
        exit_status = stdout.channel.recv_exit_status()
        if exit_status != 0:
            print(f'ERROR in query [{query[:50]}...]:', stderr.read().decode())

    # Fix all photo extensions to .jpg for banners and .jpg for blog3, but keep .png for logo
    run_sql("UPDATE categories SET photo = REPLACE(photo, '.png', '.jpg')")
    run_sql("UPDATE products SET photo = REPLACE(photo, '.png', '.jpg')")
    run_sql("UPDATE banners SET photo = REPLACE(photo, '.png', '.jpg')")
    run_sql("UPDATE categories SET photo = REPLACE(photo, 'blog_3', 'blog3')")
    run_sql("UPDATE products SET photo = REPLACE(photo, 'blog_3', 'blog3')")

    ssh.close()
    print('Photo extensions updated.')
except Exception as e:
    print('Error:', e)
