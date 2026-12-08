from database.connection import DatabaseConnection


def createTables():
    db_config = cursor = None
    try:
        db_config = DatabaseConnection()
        cursor = db_config.cursor()

        users_table_query = 