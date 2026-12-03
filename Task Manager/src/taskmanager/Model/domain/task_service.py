from ..database.database import DbService
from datetime import  datetime

class TaskService():

    async def get_tasks(login):
        return await DbService.get_tasks_db(login)

    async def create_task(task, login):
        return await DbService.create_task(task, login)

    async def change_description(description):
        pass

    async def change_title(title):
        pass