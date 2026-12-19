import jwt
import bcrypt 
from datetime import timedelta, datetime
from ...config import AuthJWT
from fastapi import Depends
from .model  import UserSchema
auth_jwt = AuthJWT()

class JwtTools:
    
    @staticmethod
    async def encode_jwt(
            payload: dict, 
            private_key=auth_jwt.private_key_path.read_text(), 
            algorithm=auth_jwt.algorithm,
            expire_minutes: int = auth_jwt.access_token_expire_minutes,
            expire_timedelta: timedelta| None = None,
            
        ):
        to_encode = payload.copy()
        now = datetime.utcnow()
        if expire_timedelta:
            expire = now + timedelta
        else:
            expire = now + timedelta(minutes=expire_minutes)
        to_encode.update(
            exp=expire,
            iat=now,
            )
        encoded = jwt.encode(to_encode, private_key, algorithm=algorithm)

        return encoded
    
    @staticmethod
    async def decode_jwt( 
            token : str | bytes , 
            public_key : str = auth_jwt.public_key_path.read_text(), 
            algorithm: str = auth_jwt.algorithm
        ):
        try:
            decoded = encoded = jwt.decode(token, public_key, algorithms=[algorithm])
        except (jwt.InvalidTokenError, jwt.InvalidKeyError):
            return False
        return decoded
    
    @staticmethod
    async def is_token(jwt_token):
        try:
            jwt.decode(jwt_token, options={"verify_signature": False})
        except (jwt.InvalidTokenError, jwt.InvalidKeyError):
            return False
        return True