import os
import re

directory = r'd:\gadiwala\Furniture-Shop\resources\views'
for root, dirs, files in os.walk(directory):
    for file in files:
        if file.endswith('.blade.php'):
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                new_content = content
                
                # Replace 'Furniture-SHOP' -> 'Gadiwalla'
                new_content = re.sub(r'(?i)Furniture-SHOP', 'Gadiwalla', new_content)
                new_content = re.sub(r'(?i)FurniturFurniture-SHOP', 'Gadiwalla', new_content)
                
                # Replace 'Furniture' -> 'Gadiwalla'
                new_content = re.sub(r'(?i)Furniture', 'Gadiwalla', new_content)
                
                # Replace '$' with '₹' where it looks like a currency symbol
                new_content = re.sub(r'\$(\d+(?:\.\d+)?)', r'₹\1', new_content)
                new_content = re.sub(r'\$\{\{', r'₹{{', new_content)
                
                if new_content != content:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    print(f'Updated: {filepath}')
            except Exception as e:
                print(f'Error reading {filepath}: {e}')
