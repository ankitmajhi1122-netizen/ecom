import os
import re

cdn_css = '<link href="https://cdnjs.cloudflare.com/ajax/libs/datatables/1.10.21/css/dataTables.bootstrap4.min.css" rel="stylesheet">'
cdn_js = '''  <script src="https://cdnjs.cloudflare.com/ajax/libs/datatables/1.10.21/js/jquery.dataTables.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/datatables/1.10.21/js/dataTables.bootstrap4.min.js"></script>'''

# List of files to update
files_to_fix = [
    r'd:\gadiwala\Furniture-Shop\resources\views\backend\category\index.blade.php',
    r'd:\gadiwala\Furniture-Shop\resources\views\backend\product\index.blade.php',
    r'd:\gadiwala\Furniture-Shop\resources\views\backend\brand\index.blade.php',
    r'd:\gadiwala\Furniture-Shop\resources\views\backend\order\index.blade.php',
    r'd:\gadiwala\Furniture-Shop\resources\views\backend\banner\index.blade.php',
    r'd:\gadiwala\Furniture-Shop\resources\views\backend\users\index.blade.php',
    r'd:\gadiwala\Furniture-Shop\resources\views\backend\coupon\index.blade.php',
    r'd:\gadiwala\Furniture-Shop\resources\views\backend\post\index.blade.php',
    r'd:\gadiwala\Furniture-Shop\resources\views\backend\post-category\index.blade.php',
    r'd:\gadiwala\Furniture-Shop\resources\views\backend\post-tag\index.blade.php',
]

for file_path in files_to_fix:
    if os.path.exists(file_path):
        print(f'Fixing {file_path}...')
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace CSS
        content = re.sub(r'<link href="\{\{asset\(\'backend/vendor/datatables/dataTables\.bootstrap4\.min\.css\'\)\}\}" rel="stylesheet">', cdn_css, content)
        
        # Replace JS
        content = re.sub(r'<script src="\{\{asset\(\'backend/vendor/datatables/jquery\.dataTables\.min\.js\'\)\}\}\"></script>\s*<script src="\{\{asset\(\'backend/vendor/datatables/dataTables\.bootstrap4\.min\.js\'\)\}\}\"></script>', cdn_js, content)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)

print('All local files updated.')
