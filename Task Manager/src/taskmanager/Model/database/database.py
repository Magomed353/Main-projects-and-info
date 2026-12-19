from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import  Session, sessionmaker
from sqlalchemy import URL, create_engine, text, insert, select, update
from .config import setting
from .model import Base , User, Task
import asyncio 

engine = create_async_engine(url=setting.DATABASE_URL, echo=True)#, pool_size=5, max_overflow=1
Session = sessionmaker(engine)

class DbService:
    
    @staticmethod
    async def drop_tables():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)

    @staticmethod
    async def create_tables():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    @staticmethod
    async def create_user(user):
        async with engine.begin() as conn:
            await conn.execute(insert(User).values(login=user.login, password=user.password_hash))

    @staticmethod
    async def create_task(task, login):
        async with engine.begin() as conn:
            await conn.execute(insert(Task).values(
                title=task.title,
                description=task.description,
                user_id=await DbService.get_user_id(login),
                start_time=task.start_time,
                end_time=task.end_time
                ))

    @staticmethod
    async def get_user_id(login):
        async with AsyncSession(engine) as conn:
            statement = select(User.id).filter_by(login=login)
            result = await conn.execute(statement)
            return result.scalar_one_or_none()
        
    @staticmethod
    async def get_hash(login):
        async with AsyncSession(engine) as conn:
            statement = select(User.password).filter_by(login=login)
            result = await conn.execute(statement)
            return result.scalar_one_or_none()

    @staticmethod
    async def get_login(login):
        async with AsyncSession(engine) as conn:
            statement = select(User.login).filter_by(login=login)
            result = await conn.execute(statement)
            return result.scalar_one_or_none()
        
    @staticmethod
    async def get_tasks(login):
        async with AsyncSession(engine) as conn:
            statement = select(User.id).filter_by(login=login)
            result = await conn.execute(statement)
            user_id = result.scalar_one_or_none()
            if user_id == None:
                return False
            
            statement = select(Task).filter_by(user_id=user_id)
            result = await conn.execute(statement)
            result = result.scalars().all()
            if len(result) == 0:
                return []
            return result

    @staticmethod
    async def get_task(task_id):
        async with AsyncSession(engine) as conn:
            statement = select(Task).filter_by(id=int(task_id))
            result = await conn.execute(statement)
            return result.scalar_one_or_none()

    @staticmethod
    async def change_description(task_id, new_description):
        async with engine.begin() as conn:

            if await DbService.get_task(task_id) == None:
                return None
            else:
                statement = (update(Task)
                            .where(Task.id == int(task_id))
                            .values(description = new_description))
                await conn.execute(statement)
            return True

    @staticmethod
    async def change_title(task_id, new_title):

        if await DbService.get_task(task_id) == None:
            return None 
        async with engine.begin() as conn:
            statement = (update(Task)
                        .where(Task.id == int(task_id))
                        .values(title = new_title))
            await conn.execute(statement)
        return True

    @staticmethod
    async def change_start_time(task_id, new_start_time):
        if await DbService.validate_new_start_time(new_start_time, task_id) == False:
            return False
        async with engine.begin() as conn:
            statement = (select(Task).where(Task.id == int(task_id)))
            result = await conn.execute(statement)
            if result.scalar_one_or_none() == None:
                return False
            else:
                statement = (update(Task)
                            .where(Task.id == int(task_id))
                            .values(start_time = new_start_time))
                await conn.execute(statement)
            return True

    @staticmethod
    async def change_end_time(task_id, new_end_time):
        async with engine.begin() as conn:
            statement = (select(Task).where(Task.id == int(task_id)))
            result = await conn.execute(statement)
            if result.scalar_one_or_none() == None:
                return False
            else:
                statement = (update(Task)
                            .where(Task.id == int(task_id))
                            .values(end_time = new_end_time))
                await conn.execute(statement)
            return True

    @staticmethod
    async def validate_new_start_time(new_start_time, task_id):
        async with AsyncSession as conn:
            statement = select(Task.end_time).where(id==int(task_id))
            result = conn.execute(statement)
            result = result.scalar_one_or_none()
            if  result == None:
                return None
            if new_start_time >= result:
                return False

            return True



написал изминение конечного времени и изменил функцию изминения стартового времени
добавил функцию validate_new_start_time, она проверяет не пытаемся ли мы назначить
стартовое время которое больше конечного. Функцию надо допилить
 