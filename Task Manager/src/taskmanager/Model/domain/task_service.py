from ..database.database import DbService
from datetime import  datetime
from fastapi.responses import JSONResponse
from fastapi import status, HTTPException

class TaskService():

    async def get_tasks(login):
        result = await DbService.get_tasks_db(login)
        if result == []:
            return JSONResponse(
                status_code=status.HTTP_200_OK,
                content={"status": True,
                        "data": [], 
                        "message": "Задачи отсутствуют",
                        }
                )
        if not result:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={"status": False, "message": "Логин не существует"}
                )
        
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"status": True,
                    "data": result
                    }
            )

    async def create_task(task, login):
        return await DbService.create_task(task, login)

    async def change_description(description):
        return await DbService.change_description(description)

    async def change_title(title):
        pass