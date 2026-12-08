import mysql.connector as SQLC
from dotenv import load_dotenv
import os

def DatabaseConnection():
    try:
        db_config = SQLC.connect(
            host=os.getenv('HOST'),
            user=os.getenv('USER'),
            password=os.getenv('PASSWORD')
            database=os.getenv('DATABASE')
        )
        return db_config
    except Exception as e:
        return "Something wrong in database connection"