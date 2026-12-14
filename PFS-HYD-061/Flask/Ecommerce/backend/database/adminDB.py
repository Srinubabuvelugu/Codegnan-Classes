from database.connection import DatabaseConnection


class AdminQueries:
    @staticmethod
    def getProducts(product_id:int|None=None):
        db_config = cursor = None
        try:
            db_config =  DatabaseConnection()
            cursor = db_config.cursor(dictionary=True)
            query = "select * from products where 1=1"
            values = []
            if product_id:
                query += " and productid = %s"
                values.append(product_id)
            cursor.execute(query, values)
            if product_id:
                data = cursor.fetchone()
            else:
                data = cursor.fetchall()
            return data or []

        except Exception as e:
            return f"Somethig wrong in \
            database/adminDB.AdminQueries.getProducts():{e}"
        finally:
            if cursor: cursor.close()
            if db_config: db_config.close()


    @staticmethod
    def addProduct(product_data:tuple[str|int]):
        db_config = cursor = None
        try:
            db_config =  DatabaseConnection()
            cursor = db_config.cursor(dictionary=True)
            query = """insert into products(productname, category,
                        description, stock, price, filename, filepath)
                            values (%s, %s, %s, %s, %s, %s, %s);"""
            cursor.execute(query, product_data)
            db_config.commit()
            return "Product added successfully"

        except Exception as e:
            return f"Somethig wrong in \
            database/adminDB.AdminQueries.addProduct():{e}"
        finally:
            if cursor: cursor.close()
            if db_config: db_config.close()

    # update product data
    @staticmethod
    def updateProduct(product_data:tuple[str|int]):
        db_config = cursor = None
        try:
            db_config =  DatabaseConnection()
            cursor = db_config.cursor(dictionary=True)
            query = """update products set productname = %s, category=%s,
                        description = %s, stock=%s, price=%s, filename=%s, filepath=%s
                        where productid = %s"""
            cursor.execute(query, product_data)
            db_config.commit()
            return "Product updated successfully"

        except Exception as e:
            return f"Somethig wrong in \
            database/adminDB.AdminQueries.updateProduct():{e}"
        finally:
            if cursor: cursor.close()
            if db_config: db_config.close()