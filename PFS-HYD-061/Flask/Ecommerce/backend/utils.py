
import bcrypt

def generateHashPassword(password:str):
    password = bcrypt.hashpw(password=password.encode('utf-8'),
                             salt=bcrypt.gensalt())
    return password