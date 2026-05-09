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
        ('Bridal Decoration', 'bridal-decoration', 'Premium bridal decoration set with flowers, elegant curtains, and golden accents.', '/storage/photos/1/products/bridal_decor.png'),
        ('Birthday Party', 'birthday-party', 'Colorful birthday party decoration with balloons, streamers, and vibrant colors.', '/storage/photos/1/products/birthday_decor.png'),
        ('Balloon Decor', 'balloon-decor', 'Creative balloon arch and balloon clusters for any festive event.', '/storage/photos/1/products/balloon_decor.png'),
        ('Corporate Events', 'corporate-events', 'Professional and elegant decor for corporate meetings and galas.', '/storage/photos/1/products/bridal_decor.png'),
        ('Party Accessories', 'party-accessories', 'Small decorative items, poppers, and party favors.', '/storage/photos/1/products/balloon_decor.png')
    ]
    
    # Brands
    brands = [
        ('MyEvent Premium', 'myevent-premium'),
        ('PartyPro', 'partypro'),
        ('DecorMagic', 'decormagic')
    ]
    
    # Products
    products = [
        ('Royal Bridal Stage', 'royal-bridal-stage', 'Luxury floral stage.', 'Complete stage setup with premium fabrics and exotic flowers.', '/storage/photos/1/products/bridal_decor.png', 10, 50000, 10, 'new', 'active', 1, 1),
        ('Deluxe Birthday Kit', 'deluxe-birthday-kit', 'All-in-one party pack.', 'Includes theme balloons, streamers, and banners.', '/storage/photos/1/products/birthday_decor.png', 50, 5000, 5, 'new', 'active', 2, 2),
        ('Rainbow Balloon Arch', 'rainbow-balloon-arch', 'Stunning balloon entrance.', '10-foot professional balloon arch in custom colors.', '/storage/photos/1/products/balloon_decor.png', 20, 8000, 15, 'hot', 'active', 3, 2),
        ('Elegant Reception Set', 'elegant-reception-set', 'Classic wedding decor.', 'Table arrangements and entrance decor for wedding receptions.', '/storage/photos/1/products/bridal_decor.png', 15, 35000, 5, 'new', 'active', 1, 3),
        ('Theme Party Backdrop', 'theme-party-backdrop', 'Customizable backdrop.', 'Perfect for photoshoots and cake tables.', '/storage/photos/1/products/birthday_decor.png', 30, 12000, 10, 'default', 'active', 2, 1),
        ('Balloon Cluster Pillar', 'balloon-cluster-pillar', 'Standing balloon pillars.', 'Set of 4 elegant balloon pillars for aisles or entrances.', '/storage/photos/1/products/balloon_decor.png', 40, 4000, 0, 'default', 'active', 3, 2),
        ('Golden Anniversary Decor', 'golden-anniversary-decor', 'Luxury gold theme.', 'Gold balloons and premium drapes for 50th anniversaries.', '/storage/photos/1/products/bridal_decor.png', 12, 25000, 20, 'new', 'active', 1, 1),
        ('Kids Birthday Safari', 'kids-birthday-safari', 'Fun animal theme.', 'Life-size animal balloons and jungle theme decor.', '/storage/photos/1/products/birthday_decor.png', 25, 15000, 10, 'hot', 'active', 2, 2)
    ]
    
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
        run_sql(f"INSERT INTO products (title, slug, summary, description, photo, stock, price, discount, status, cat_id, brand_id, is_featured, created_at, updated_at) VALUES ('{title}', '{slug}', '{summary}', '{desc}', '{photo}', {stock}, {price}, {discount}, '{status}', {cat_id}, {brand_id}, 1, NOW(), NOW());")
        run_sql(f"UPDATE products SET \\`condition\\`='{cond}' WHERE slug='{slug}';")

    banners = [
        ('Premium Event Decor', 'premium-event-decor', '/storage/photos/1/products/bridal_decor.png', 'Make your special moments unforgettable with MyEvent.'),
        ('Fun Birthday Parties', 'fun-birthday-parties', '/storage/photos/1/products/birthday_decor.png', 'Vibrant decorations for all ages.'),
        ('Creative Balloon Art', 'creative-balloon-art', '/storage/photos/1/products/balloon_decor.png', 'Stunning balloon designs for every occasion.')
    ]
    for title, slug, photo, desc in banners:
        run_sql(f"INSERT INTO banners (title, slug, photo, description, status, created_at, updated_at) VALUES ('{title}', '{slug}', '{photo}', '{desc}', 'active', NOW(), NOW());")

    ssh.close()
    print('Seeding completed successfully with MyEvent event products.')
except Exception as e:
    print('Error:', e)
