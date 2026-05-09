import os
import re

root_dir = r'd:\myeventfactory\Furniture-Shop\resources\views'

replacements = [
    (r'(?i)Gadiwalla', 'MyEvent'),
    (r'(?i)Gadiwala', 'MyEvent'),
    (r'(?i)Gadiwal', 'MyEvent'),
    (r'(?i)FurniturMyEvent', 'MyEvent'), # Cleanup if we did double replace
    (r'(?i)Furniture', 'Event')
]

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.blade.php'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            new_content = content
            for old, new in replacements:
                new_content = re.sub(old, new, new_content)
            
            if new_content != content:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Updated: {path}")

print("Replacement in views completed.")
