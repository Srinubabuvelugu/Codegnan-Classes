from database.connection import getCursor


class AdminQueries:
    @staticmethod
    def getProducts(product_id: int | None = None):
        with getCursor() as cursor:
            if product_id:
                cursor.execute("select * from products where productid = %s", (product_id,))
                return cursor.fetchone() or {}
            cursor.execute("select * from products order by productid desc")
            return cursor.fetchall()

    @staticmethod
    def addProduct(product_data: tuple):
        with getCursor(commit=True) as cursor:
            cursor.execute(
                """insert into products(productname, category, description,
                                        stock, price, filename, filepath)
                   values (%s, %s, %s, %s, %s, %s, %s)""",
                product_data,
            )
        return "Product added successfully"

    @staticmethod
    def updateProduct(product_data: tuple):
        with getCursor(commit=True) as cursor:
            cursor.execute(
                """update products set productname=%s, category=%s, description=%s,
                          stock=%s, price=%s, filename=%s, filepath=%s
                   where productid=%s""",
                product_data,
            )
        return "Product updated successfully"

    @staticmethod
    def dashboardStats():
        with getCursor() as cursor:
            cursor.execute(
                """select
                     (select count(*) from products where is_active = TRUE) as total_products,
                     (select count(*) from users where role = 'user') as total_users,
                     (select count(*) from orders) as total_orders,
                     (select coalesce(sum(totalamount), 0) from orders
                        where status <> 'cancelled') as total_amount"""
            )
            return cursor.fetchone()
