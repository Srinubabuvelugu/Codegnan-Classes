from database.connection import DatabaseConnection


# define authentication class
class AuthenticationQueries:
    @staticmethod
    def getUserData(email:str):
        db_config = cursor = None
        try:
            db_config = DatabaseConnection()
            cursor = db_config.cursor(dictionary=True)

            #body
            query = "select * from users where email = %s"
            cursor.execute(query, (email, ))
            user = cursor.fetchone()
            return user or {}

        except Exception as e:
            return f"something wrong in \
                    database/authDB/Authentication.getUserData():{e}"
        finally:
            if cursor:
                cursor.close()
            if db_config:
                db_config.close()


    # create user account
    @staticmethod
    def createAccount(name:str, email:str, phone:str, password:str):
        db_config = cursor = None
        try:
            db_config = DatabaseConnection()
            cursor = db_config.cursor(dictionary=True)

            #body
            query = """insert into users(username, email, phone, hashpassword)
                        values (%s, %s, %s, %s)"""
            cursor.execute(query, (name, email,phone, password))
            db_config.commit()
            return "Account created successfully"

        except Exception as e:
            return f"something wrong in \
                    database/authDB/Authentication.createAccount():{e}"
        finally:
            if cursor:
                cursor.close()
            if db_config:
                db_config.close()
            