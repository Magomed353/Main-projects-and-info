from ..database.database import DbService
class UserService():

    @staticmethod
    async def add_user(new_user):
        await DbService.create_user(new_user)

    @staticmethod
    async def get_password_hash_us(login):
        return await DbService.get_hash_db(login)

    @staticmethod
    async def get_login_us(login):
        return await DbService.get_login_db(login)