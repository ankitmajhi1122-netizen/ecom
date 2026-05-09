import paramiko
import os

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

app_dir = 'domains/dimgrey-gaur-408933.hostingersite.com/myevent'

local_img_dir = r'd:\myeventfactory\Furniture-Shop\public\storage\photos\1\products'
remote_img_dir = f'{app_dir}/storage/app/public/photos/1/products'

images = ['bridal_decor.png', 'birthday_decor.png', 'balloon_decor.png']

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port, user, password, timeout=10)
    
    # 1. Force fix permissions on public/storage so we can delete it
    print('Fixing permissions on public/storage...')
    ssh.exec_command(f'chmod -R 777 {app_dir}/public/storage')
    
    # 2. Delete the physical storage folder in public
    print('Deleting public/storage folder...')
    ssh.exec_command(f'rm -rf {app_dir}/public/storage')
    
    # 3. Create the symlink
    print('Creating symlink...')
    stdin, stdout, stderr = ssh.exec_command(f'cd {app_dir}/public && ln -s ../storage/app/public storage')
    print('STDOUT:', stdout.read().decode())
    print('STDERR:', stderr.read().decode())
    
    # 4. Create remote image directory
    print('Creating remote image directory...')
    ssh.exec_command(f'mkdir -p {remote_img_dir}')
    ssh.exec_command(f'chmod -R 775 {app_dir}/storage')
    
    # 5. Upload images
    print('Uploading images...')
    sftp = ssh.open_sftp()
    for img in images:
        local_path = os.path.join(local_img_dir, img)
        remote_path = f'{remote_img_dir}/{img}'
        if os.path.exists(local_path):
            print(f'Uploading {img}...')
            sftp.put(local_path, remote_path)
        else:
            print(f'Local file not found: {local_path}')
    sftp.close()
    
    # 6. Clear cache again
    print('Clearing cache...')
    ssh.exec_command(f'cd {app_dir} && /opt/alt/php81/usr/bin/php artisan config:cache')
    
    ssh.close()
    print('Done.')
except Exception as e:
    print('Error:', e)
