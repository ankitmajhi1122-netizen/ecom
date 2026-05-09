import zipfile
import os

def zip_dir(path, zip_handler, base_dir):
    for root, dirs, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)
            # Create a relative path for the zip file using forward slashes
            rel_path = os.path.relpath(file_path, base_dir).replace('\\', '/')
            zip_handler.write(file_path, rel_path)

base_public = r'd:\myeventfactory\Furniture-Shop\public'
zip_name = r'd:\myeventfactory\public_assets_fixed.zip'

folders = ['frontend', 'backend', 'css', 'js', 'images', 'vendor']

with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zip_h:
    for folder in folders:
        folder_path = os.path.join(base_public, folder)
        if os.path.exists(folder_path):
            print(f'Zipping {folder}...')
            zip_dir(folder_path, zip_h, base_public)
        else:
            print(f'Folder not found: {folder_path}')

print('Zip created successfully.')
