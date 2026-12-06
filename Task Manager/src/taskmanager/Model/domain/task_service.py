from ..database.database import DbService
from datetime import  datetime
from fastapi.responses import JSONResponse
from fastapi import status, HTTPException
from fastapi.encoders import jsonable_encoder

class TaskService():


    async def create_task(task, login):
            return await DbService.create_task(task, login)

    async def get_tasks(login):
        result = await DbService.get_tasks(login)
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
                    "data": jsonable_encoder(result),
                    }
            )

    async def get_task(task_id, login):
        result = await DbService.get_task(task_id)
        if result == None:
            return JSONResponse(
                        status_code=status.HTTP_404_NOT_FOUND,
                        content={
                         "status": False,
                         "data": None
                        }
                    )
        return JSONResponse(
                    status_code=status.HTTP_200_OK,
                    content={
                        "status": True,
                        "data": jsonable_encoder(result)
                        }
                    )
    
    async def change_description(task_id, description):
        if await DbService.change_description(task_id, description) == None:
            print("GGGG")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Задача не обнаружена"
                )
        print("GGGG2")
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"status": True, "message": "Описание изменено"}
            )

    async def change_title(title):
        pass