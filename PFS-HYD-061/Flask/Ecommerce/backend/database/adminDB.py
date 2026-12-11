from database.connection import DatabaseConnection


class AdminQueries:
    @staticmethod
    def getProducts():
        db_config = cursor = None
        try:
            db_config =  DatabaseConnection()
            cursor = db_config.cursor(dictionary=True)
            query = "select * from products;"
            cursor.execute(query)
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