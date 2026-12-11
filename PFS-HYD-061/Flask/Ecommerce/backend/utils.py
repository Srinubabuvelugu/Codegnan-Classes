
import bcrypt

def generateHashPassword(password:str):
    password = bcrypt.hashpw(password=password.encode('utf-8'),
                             salt=bcrypt.gensalt())
    return password

def verifyHashPassword(hash_password:str, password:str):
    status = bcrypt.checkpw(password=password.encode('utf-8'),
                        hashed_password=hash_password.encode('utf-8'))
    return status
