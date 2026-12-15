from database.connection import getCursor

# filepath is internal, so it is never selected for the storefront
PUBLIC_COLUMNS = """productid, productname, category, description,
                    stock, price, filename"""


class UserQueries:
    @staticmethod
    def products(product_id: int | None = None):
        with getCursor() as cursor:
            if product_id:
                cursor.execute(
                    f"select {PUBLIC_COLUMNS} from products "
                    "where productid = %s and is_active = TRUE",
                    (product_id,),
                )
                return cursor.fetchone() or {}
            cursor.execute(
                f"select {PUBLIC_COLUMNS} from products "
                "where is_active = TRUE order by productid desc"
            )
            return cursor.fetchall()

    @staticmethod
    def addToCart(productid: int, userid: int, quantity: int = 1):
        with getCursor(commit=True) as cursor:
            cursor.execute(
                """insert into cart(productid, userid, quantity)
                   values (%s, %s, %s)
                   on duplicate key update quantity = quantity + values(quantity)""",
                (productid, userid, quantity),
            )
        return "Item added to cart"

    @staticmethod
    def cart(userid: int):
        with getCursor() as cursor:
            cursor.execute(
                """select c.cartid, c.productid, p.productname, p.filename,
                          p.price, c.quantity, (p.price * c.quantity) as subtotal
                   from cart c
                   inner join products p on c.productid = p.productid
                   where c.userid = %s""",
                (userid,),
            )
            return cursor.fetchall()

    @staticmethod
    def updateCartItem(cartid: int, userid: int, quantity: int):
        with getCursor(commit=True) as cursor:
            cursor.execute(
                "update cart set quantity = %s where cartid = %s and userid = %s",
                (quantity, cartid, userid),
            )
            return cursor.rowcount

    @staticmethod
    def removeCartItem(cartid: int, userid: int):
        with getCursor(commit=True) as cursor:
            cursor.execute(
                "delete from cart where cartid = %s and userid = %s", (cartid, userid)
            )
            return cursor.rowcount
