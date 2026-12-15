from database.connection import DatabaseConnection

class UserQueries:
    @staticmethod
    def addToCart(productid:int, userid:int, quantity:int=1):
        db_config = cursor = None
        try:
            db_config =  DatabaseConnection()
            cursor = db_config.cursor(dictionary=True)
            query = """update cart set quantity = quantity + %s 
            where userid = %s and productid = %s"""
            cursor.execute(query, (quantity, userid, productid))
            # changed rows count
            updated_rows_count = cursor.rowcount
            if updated_rows_count:
                db_config.commit()
                return "cart item quantity updated"
            
            query = """insert into cart(productid, userid, quantity)
                        values(%s, %s, %s);"""
            cursor.execute(query, (productid, userid, quantity))
            db_config.commit()
            return "Item added to cart"

        except Exception as e:
            return f"Somethig wrong in \
            database/userDB.UserQueries.addToCart():{e}"
        finally:
            if cursor: cursor.close()
            if db_config: db_config.close()


    # view cart
    @staticmethod
    def cart(userid:int):
        db_config = cursor = None
        try:
            db_config =  DatabaseConnection()
            cursor = db_config.cursor(dictionary=True)
            query = """select c.cartid, c.productid, p.productname, p.price, c.quantity,
            (p.price * c.quantity) as subtotal from cart c
            inner join products p
            on c.productid = p.productid
            where c.userid = %s;"""
            cursor.execute(query, (userid, ))
            cart_items = cursor.fetchall() or []
            return cart_items

        except Exception as e:
            return f"Somethig wrong in \
            database/userDB.UserQueries.cart():{e}"
        finally:
            if cursor: cursor.close()
            if db_config: db_config.close()