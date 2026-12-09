import mysql.connector as SQLC
from dotenv import load_dotenv
import os

load_dotenv()

def DatabaseConnection():
    try:
        db_config = SQLC.connect(
            host=os.getenv('HOST', 'localhost'),
            user=os.getenv('USER', 'root'),
            password=os.getenv('PASSWORD', 'root'),
            database=os.getenv('DATABASE', 'shopzone')
        )
        return db_config
    except Exception as e:
        return f"Something wrong in database connection:{e}"