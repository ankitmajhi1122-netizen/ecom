import paramiko
import os
import zipfile
import io

host = '145.79.212.201'
port = 65002
user = 'u276796116'
password = 'Jyoti@45r'

base = 'domains/dimgrey-gaur-408933.hostingersite.com/gadiwalla'

# Files changed in the mobile fix
changed_files = [
    # (local_path, remote_relative_path_inside_gadiwalla)
    (
        r'd:\gadiwala\Furniture-Shop\resources\views\frontend\layouts\head.blade.php',
        'resources/views/frontend/layouts/head.blade.php'
    ),
    (
        r'd:\gadiwala\Furniture-Shop\resources\views\frontend\layouts\header.blade.php',
        'resources/views/frontend/layouts/header.blade.php'
    ),
    (
        r'd:\gadiwala\Furniture-Shop\public\frontend\css\responsive.css',
        'public/frontend/css/responsive.css'
    ),
    (
        r'd:\gadiwala\Furniture-Shop\resources\views\frontend\index.blade.php',
        'resources/views/frontend/index.blade.php'
    ),
]

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    print(f'Connecting to {host}:{port}...')
    ssh.connect(host, port, user, password, timeout=15)
    print('Connected!')

    sftp = ssh.open_sftp()

    for local_path, remote_rel in changed_files:
        remote_path = f'{base}/{remote_rel}'
        # Ensure remote directory exists
        remote_dir = '/'.join(remote_path.split('/')[:-1])
        try:
            sftp.stat(remote_dir)
        except FileNotFoundError:
            # mkdir -p equivalent
            ssh.exec_command(f'mkdir -p {remote_dir}')

        print(f'Uploading: {os.path.basename(local_path)} -> {remote_path}')
        sftp.put(local_path, remote_path)
        print(f'  [OK]')

    sftp.close()

    # Clear Laravel caches thoroughly
    post_cmds = [
        f'cd {base} && /opt/alt/php82/usr/bin/php artisan optimize:clear',
        f'cd {base} && /opt/alt/php82/usr/bin/php artisan view:clear',
        f'cd {base} && /opt/alt/php82/usr/bin/php artisan config:cache',
    ]

    print('\nClearing Laravel caches...')
    for cmd in post_cmds:
        print(f'  Running: {cmd}')
        stdin, stdout, stderr = ssh.exec_command(cmd)
        exit_status = stdout.channel.recv_exit_status()
        out = stdout.read().decode().strip()
        err = stderr.read().decode().strip()
        if out:
            print(f'  STDOUT: {out}')
        if err:
            print(f'  STDERR: {err}')

    ssh.close()
    print('\n[SUCCESS] Mobile fix deployed successfully!')
    print('Visit your site on mobile to verify.')

except Exception as e:
    print(f'\n[ERROR]: {e}')
