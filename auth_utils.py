from passlib.context  import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta

Secret_key = 'secret'
Algo = 'HS256'
Access_Token_Expire_Minutes = 30


pwd_context = CryptContext(schemes=["argon2"],
                            deprecated="auto")

def hash_pw(password: str):
        return pwd_context.hash(password)

def verify_pw(plain_pw, hashed_pw):
        return pwd_context.verify(plain_pw, hashed_pw)

def create_access_token(data: dict, expires_delta: timedelta = None):
        to_encode = data.copy()
        expire_time = datetime.utcnow() + (expires_delta if expires_delta else timedelta(minutes=Access_Token_Expire_Minutes))
        to_encode.update({"exp": expire_time})
        encoded_jwt = jwt.encode(to_encode, Secret_key, algorithm=Algo)
        return encoded_jwt

def decode_access_token(token: str):
        try:
            payload = jwt.decode(token, Secret_key, algorithms=[Algo])
            return payload
        except JWTError:
            return None