import re

input_sql_file = r'd:\myeventfactory\Furniture-Shop\database\furnitureDB.sql'
output_sql_file = r'd:\myeventfactory\Furniture-Shop\database\myeventDB.sql'

with open(input_sql_file, 'r', encoding='utf-8') as f:
    sql = f.read()

# Replace general occurrences
sql = re.sub(r"(?i)'Furniture'", "'MyEvent'", sql)
sql = re.sub(r"(?i)'FurniturFurniture-SHOP'", "'MyEvent'", sql)
sql = re.sub(r"(?i)'Furniture-SHOP'", "'MyEvent'", sql)
sql = re.sub(r"(?i)'Gadiwalla'", "'MyEvent'", sql)

# Optional: Replace some demo data if we want
# Banners
sql = re.sub(r"Up to 10%", "Up to 50% on Event Decor", sql)

# Categories - Travel, Electronics, Cloths -> let's make them Event related
sql = re.sub(r"\('Travel', 'contrary',", "('Bridal', 'bridal',", sql)
sql = re.sub(r"\('Electronics', 'richard',", "('Birthday', 'birthday',", sql)
sql = re.sub(r"\('Cloths', 'cloths',", "('Balloon', 'balloon',", sql)

# Banners might have 'Banner', etc. Just let them be.
# We mostly just want to replace Furniture with MyEvent

# Replace DB schema references
sql = re.sub(r"`furnituredb`", "`u276796116_myevent`", sql)

with open(output_sql_file, 'w', encoding='utf-8') as f:
    f.write(sql)

print(f"Created {output_sql_file}")
