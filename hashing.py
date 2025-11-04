from passlib.context import CryptContext

pwd_cxt = CryptContext(schemes = ["sha256_crypt"])




class Hash():
    def bcrypt(password:str):
        return pwd_cxt.hash(password)
    def verify(hashed_paasword,plain_password):
        return pwd_cxt.verify(plain_password,hashed_paasword)