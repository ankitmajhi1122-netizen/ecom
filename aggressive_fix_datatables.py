import os
import re

cdn_css = '<link href="https://cdnjs.cloudflare.com/ajax/libs/datatables/1.10.21/css/dataTables.bootstrap4.min.css" rel="stylesheet">'
cdn_js = '''  <script src="https://cdnjs.cloudflare.com/ajax/libs/datatables/1.10.21/js/jquery.dataTables.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/datatables/1.10.21/js/dataTables.bootstrap4.min.js"></script>'''

root_dir = r'd:\gadiwala\Furniture-Shop\resources\views\backend'

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.blade.php'):
            file_path = os.path.join(root, file)
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            orig_content = content
            
            # Replace CSS
            content = re.sub(r'<link href="\{\{asset\(\'backend/vendor/datatables/dataTables\.bootstrap4\.min\.css\'\)\}\}" rel="stylesheet">', cdn_css, content)
            
            # Replace JS
            content = re.sub(r'<script src="\{\{asset\(\'backend/vendor/datatables/jquery\.dataTables\.min\.js\'\)\}\}\"></script>\s*<script src="\{\{asset\(\'backend/vendor/datatables/dataTables\.bootstrap4\.min\.js\'\)\}\}\"></script>', cdn_js, content)
            
            if content != orig_content:
                print(f'Fixed {file_path}')
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)

print('Done.')
