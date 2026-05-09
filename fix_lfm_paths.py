import os
import re

root_dir = r'd:\gadiwala\Furniture-Shop\resources\views\backend'

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.blade.php'):
            file_path = os.path.join(root, file)
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            orig_content = content
            
            # Replace hardcoded vendor path with asset() helper
            content = re.sub(r'src="/vendor/laravel-filemanager/js/stand-alone-button\.js"', 'src="{{asset(\'vendor/laravel-filemanager/js/stand-alone-button.js\')}}"', content)
            
            if content != orig_content:
                print(f'Fixed {file_path}')
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)

print('Done.')
