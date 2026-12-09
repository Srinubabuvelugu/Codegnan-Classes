from database.connection import DatabaseConnection


def createTables():
    db_config = cursor = None

    try:
        db_config = DatabaseConnection()
        print(db_config)
        cursor = db_config.cursor()

        users_table_query = """CREATE TABLE IF NOT EXISTS users (
            userid BIGINT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) NOT NULL,
            email VARCHAR(100) NOT NULL UNIQUE,
            hashpassword VARCHAR(255) NOT NULL,
            phone VARCHAR(15),
            role ENUM('admin', 'user') DEFAULT 'user',
            gender ENUM('male', 'female'),
            profilename VARCHAR(255),
            profilepath VARCHAR(255),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                ON UPDATE CURRENT_TIMESTAMP
        )"""

        products_table_query = """CREATE TABLE IF NOT EXISTS products (
            productid BIGINT AUTO_INCREMENT PRIMARY KEY,
            productname VARCHAR(100) NOT NULL,
            category VARCHAR(100) NOT NULL,
            description TEXT,
            stock INT DEFAULT 0,
            price DECIMAL(10,2) DEFAULT 0.00,
            filename VARCHAR(255),
            filepath VARCHAR(255),
            is_active BOOLEAN DEFAULT TRUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                ON UPDATE CURRENT_TIMESTAMP
        )"""

        orders_table_query = """CREATE TABLE IF NOT EXISTS orders (
            orderid BIGINT AUTO_INCREMENT PRIMARY KEY,
            userid BIGINT NOT NULL,
            status ENUM(
                'ordered',
                'shipping',
                'out for delivery',
                'delivered',
                'cancelled'
            ) DEFAULT 'ordered',
            itemscount INT DEFAULT 0,
            payment_method ENUM('cash', 'online'),
            totalamount DECIMAL(10,2) DEFAULT 0.00,
            orderedtime TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            delivered_date DATE,
            FOREIGN KEY (userid) REFERENCES users(userid)
        )"""

        order_details_table_query = """CREATE TABLE IF NOT EXISTS order_details (
            order_detail_id BIGINT AUTO_INCREMENT PRIMARY KEY,
            orderid BIGINT NOT NULL,
            productid BIGINT NOT NULL,
            price DECIMAL(10,2) NOT NULL,
            quantity INT DEFAULT 1,
            subtotal DECIMAL(10,2) GENERATED ALWAYS AS (price * quantity) STORED,
            FOREIGN KEY (orderid) REFERENCES orders(orderid),
            FOREIGN KEY (productid) REFERENCES products(productid)
        )"""

        payments_table_query = """CREATE TABLE IF NOT EXISTS payments (
            paymentid BIGINT AUTO_INCREMENT PRIMARY KEY,
            orderid BIGINT NOT NULL,
            userid BIGINT NOT NULL,
            razorpay_id VARCHAR(255),
            status ENUM('success', 'failed', 'pending')
                DEFAULT 'pending',
            amount DECIMAL(10,2) DEFAULT 0.00,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (orderid) REFERENCES orders(orderid),
            FOREIGN KEY (userid) REFERENCES users(userid)
        )"""

        cart_table_query = """CREATE TABLE IF NOT EXISTS cart (
            cartid BIGINT AUTO_INCREMENT PRIMARY KEY,
            userid BIGINT NOT NULL,
            productid BIGINT NOT NULL,
            quantity INT DEFAULT 1,
            FOREIGN KEY (userid) REFERENCES users(userid),
            FOREIGN KEY (productid) REFERENCES products(productid),
            UNIQUE (userid, productid)
        )"""

        # Store all table queries in a list
        tables_queries = [
            users_table_query,
            products_table_query,
            orders_table_query,
            order_details_table_query,
            payments_table_query,
            cart_table_query
        ]

        # Execute all queries
        for query in tables_queries:
            cursor.execute(query)

        db_config.commit()

        return "All tables created successfully!"

    except Exception as e:
        if db_config:
            db_config.rollback()

        return f"Error creating tables:{e}"

    finally:
        if cursor:
            cursor.close()

        if db_config:
            db_config.close()