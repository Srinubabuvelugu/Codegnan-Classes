from database.connection import getCursor


class AuthenticationQueries:
    @staticmethod
    def getUserData(email: str):
        with getCursor() as cursor:
            cursor.execute("select * from users where email = %s", (email,))
            return cursor.fetchone() or {}

    @staticmethod
    def createAccount(name: str, email: str, phone: str, password: str):
        with getCursor(commit=True) as cursor:
            cursor.execute(
                """insert into users(username, email, phone, hashpassword)
                   values (%s, %s, %s, %s)""",
                (name, email, phone, password),
            )
        return "Account created successfully"
