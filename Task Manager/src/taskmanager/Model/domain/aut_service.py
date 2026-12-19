import asyncio
import bcrypt
from fastapi import FastAPI, status, HTTPException, Depends
from fastapi.responses import JSONResponse
from .user_service import UserService 
from .model import UserSchema, TokenSchema
from .jwt_service import JwtTools

class auth_service():

    @staticmethod
    async def registration(login, password):
        if await UserService.get_login_us(login) != None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"status": False, "message":"Логин уже существует"}
            )
        password_hash = await auth_service.hash_password(password)
        new_user = UserSchema(login=login, password_hash=password_hash)
        await UserService.add_user(new_user)

        payload = {"sub": login}
        jwt_token = await JwtTools.encode_jwt(payload)
        return  JSONResponse(
                    status_code=status.HTTP_201_CREATED,
                    content={"status": True, 
                             "message":"Регистрация прошла успешно",
                             "access_token": jwt_token,
                             "token_type": "bearer",
                            }
                )
    
    @staticmethod 
    async def authentification(user):
        if await auth_service.verify_auth_data(user.login, user.password_hash) == False:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={"status": False,"message": "Неверный логин или пароль"}
                )
        payload = {"sub": user.login}
        jwt_token = await JwtTools.encode_jwt(payload)
        return JSONResponse(
                status_code=status.HTTP_200_OK,
                content={"status": True, 
                         "message": "Аутентификация выполнена",
                         "access_token": jwt_token,
                         "token_type": "bearer",
                         }
                )

    @staticmethod
    async def authorization(jwt_token, login):

        payload = await JwtTools.decode_jwt(jwt_token)
        if payload.get("sub") != login:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={"status": False, "message": "Подпись не соответствует логину"}
                )
        if not payload:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={"status": False, "message": "Подпись не действительна"} 
                )
        if not await JwtTools.is_token(jwt_token):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={"status": False, "message": "Неверный тип jwt токена"}
            )
        else:
            return JSONResponse(
                status_code=status.HTTP_200_OK,
                content={"status": True, "message": "Авторизация прошла успешно"} 
                )
        
    @staticmethod
    async def hash_password(password):
        salt = bcrypt.gensalt()
        password_hash = bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")
        return password_hash
    
    @staticmethod
    async def verify_auth_data(login, password):
        hash = await UserService.get_password_hash_us(login)
        if hash == None:
            return False
        if not bcrypt.checkpw(password.encode("utf-8"), hash.encode("utf-8")):
            return False
        return True

    @staticmethod
    async def verify_login(login):
        if await UserService.get_login_us(login) == None:
            return False
        return True