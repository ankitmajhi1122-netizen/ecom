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
    
    # Categories
    categories = [
        ('Memory Foam', 'memory-foam', 'Luxury memory foam mattresses for pressure relief.', '/storage/photos/1/Banner/banner-01.png'),
        ('Orthopedic', 'orthopedic', 'Designed for back support and spinal alignment.', '/storage/photos/1/Banner/banner-06.png'),
        ('Hybrid Mattresses', 'hybrid-mattresses', 'Combination of springs and foam for the best of both worlds.', '/storage/photos/1/Banner/banner-07.png'),
        ('Spring Mattresses', 'spring-mattresses', 'Classic bouncy support with high-quality coils.', '/storage/photos/1/Banner/banner-06.png'),
        ('Latex Mattresses', 'latex-mattresses', 'Eco-friendly and durable natural latex mattresses.', '/storage/photos/1/Banner/banner-01.png'),
        ('Pillows & Accessories', 'accessories', 'Complete your sleep setup with premium pillows.', '/storage/photos/1/blog3.jpg')
    ]
    
    # Brands
    brands = [
        ('Gadiwalla Premium', 'gadiwalla-premium'),
        ('Gadiwalla Eco', 'gadiwalla-eco'),
        ('Sleepwell', 'sleepwell')
    ]
    
    # Products
    products = [
        ('CloudComfort Memory Foam', 'cloudcomfort-memory-foam', 'Soft and breathable.', 'Premium memory foam mattress with cooling gel technology.', '/storage/photos/1/Banner/banner-01.png', 50, 15000, 10, 'new', 'active', 1, 1),
        ('BackSupport Ortho', 'backsupport-ortho', 'Firm support for back.', 'Recommended by doctors for spinal alignment.', '/storage/photos/1/Banner/banner-06.png', 30, 18500, 5, 'new', 'active', 2, 1),
        ('Hybrid Luxe Elite', 'hybrid-luxe-elite', 'Best of both worlds.', 'Pocket springs with a thick layer of memory foam on top.', '/storage/photos/1/Banner/banner-07.png', 20, 25000, 15, 'hot', 'active', 3, 2),
        ('Classic Coils Pro', 'classic-coils-pro', 'Traditional spring.', 'Durable spring mattress for long-lasting comfort.', '/storage/photos/1/Banner/banner-06.png', 40, 12000, 0, 'default', 'active', 4, 3),
        ('Natural Latex Zen', 'natural-latex-zen', 'Organic and pure.', '100% natural latex mattress with organic cotton cover.', '/storage/photos/1/Banner/banner-01.png', 15, 35000, 5, 'new', 'active', 5, 2),
        ('OrthoRelax Firm', 'orthorelax-firm', 'Very firm support.', 'Heavy-duty orthopedic mattress for maximum back relief.', '/storage/photos/1/Banner/banner-06.png', 25, 21000, 10, 'hot', 'active', 2, 1),
        ('Gadiwalla Hybrid Gold', 'gadiwalla-hybrid-gold', 'Luxury hybrid.', '5-zone pocket spring system with memory foam.', '/storage/photos/1/Banner/banner-07.png', 12, 45000, 20, 'new', 'active', 3, 1),
        ('CoolGel Memory Foam', 'coolgel-memory-foam', 'Stays cool all night.', 'Advanced cooling gel infused memory foam.', '/storage/photos/1/Banner/banner-01.png', 35, 22000, 10, 'default', 'active', 1, 2),
        ('EcoSleep Bamboo', 'ecosleep-bamboo', 'Bamboo fiber cover.', 'Eco-friendly materials for a sustainable sleep.', '/storage/photos/1/Banner/banner-01.png', 22, 19000, 5, 'new', 'active', 5, 2),
        ('Hotel Comfort Spring', 'hotel-comfort-spring', 'Hotel like feel.', 'Luxury spring mattress used in premium hotels.', '/storage/photos/1/Banner/banner-07.png', 18, 28000, 12, 'hot', 'active', 4, 3),
        ('Cervical Relief Pillow', 'cervical-relief-pillow', 'Neck support.', 'Ergonomic pillow for neck pain relief.', '/storage/photos/1/blog_3.png', 100, 1200, 0, 'new', 'active', 6, 1),
        ('Memory Foam Pillow', 'memory-foam-pillow', 'Soft and contouring.', 'High-density memory foam pillow.', '/storage/photos/1/blog_3.png', 80, 1500, 10, 'default', 'active', 6, 1)
    ]
    
    # Use double quotes for the shell command, and escape backticks or don't use them for column names unless necessary
    # 'condition' is a reserved word in MySQL so we need to quote it, but for bash we use \"
    
    def run_sql(query):
        cmd = f'mysql -u {db_user} -p"{db_pass}" {db_name} -e "{query}"'
        stdin, stdout, stderr = ssh.exec_command(cmd)
        exit_status = stdout.channel.recv_exit_status()
        if exit_status != 0:
            print(f'ERROR in query [{query[:50]}...]:', stderr.read().decode())

    run_sql("SET FOREIGN_KEY_CHECKS = 0; TRUNCATE categories; TRUNCATE brands; TRUNCATE products; TRUNCATE banners; SET FOREIGN_KEY_CHECKS = 1;")

    for title, slug, summary, photo in categories:
        run_sql(f"INSERT INTO categories (title, slug, summary, photo, is_parent, status, created_at, updated_at) VALUES ('{title}', '{slug}', '{summary}', '{photo}', 1, 'active', NOW(), NOW());")
        
    for title, slug in brands:
        run_sql(f"INSERT INTO brands (title, slug, status, created_at, updated_at) VALUES ('{title}', '{slug}', 'active', NOW(), NOW());")
        
    for title, slug, summary, desc, photo, stock, price, discount, cond, status, cat_id, brand_id in products:
        # Avoid backticks that bash eats
        run_sql(f"INSERT INTO products (title, slug, summary, description, photo, stock, price, discount, status, cat_id, brand_id, is_featured, created_at, updated_at) VALUES ('{title}', '{slug}', '{summary}', '{desc}', '{photo}', {stock}, {price}, {discount}, '{status}', {cat_id}, {brand_id}, 1, NOW(), NOW());")
        # Update the condition separately if needed, or just use another way
        run_sql(f"UPDATE products SET `condition`='{cond}' WHERE slug='{slug}';")

    banners = [
        ('Premium Mattresses', 'premium-mattresses', '/storage/photos/1/Banner/banner-01.png', 'Experience the best sleep with Gadiwalla.'),
        ('Orthopedic Support', 'orthopedic-support', '/storage/photos/1/Banner/banner-06.png', 'Fix your back pain today.'),
        ('New Hybrid Collection', 'new-hybrid-collection', '/storage/photos/1/Banner/banner-07.png', 'Modern technology for your bed.')
    ]
    for title, slug, photo, desc in banners:
        run_sql(f"INSERT INTO banners (title, slug, photo, description, status, created_at, updated_at) VALUES ('{title}', '{slug}', '{photo}', '{desc}', 'active', NOW(), NOW());")

    ssh.close()
    print('Seeding completed successfully.')
except Exception as e:
    print('Error:', e)
