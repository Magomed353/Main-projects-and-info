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
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Задача не обнаружена"
                )
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"status": True, "message": "Описание изменено"}
            )

    async def change_title(task_id, title):
        if await DbService.change_title(task_id, title) == None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"status": False, "message": "Задача не обнаружена"}    
            )
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"status": True, "message": "Название изменено"}
            )

    async def change_start_time(task_id, start_time):
        if start_time < datetime.now(tz=start_time.tzinfo):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"status": False, "message": "Не корректное время"}
                )
        if DbService.change_start_time(task_id, start_time) == False:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"status": False, "message": "Задание не обнаружено"}
            )
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"status": True, "message": "Время изменено"}
            )


    async def change_end_time(task_id, end_time):
        if end_time < datetime.now(tz=end_time.tzinfo):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"status": False, "message": "Не корректное время"}
                )
        if await DbService.change_end_time(task_id, end_time) == False:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"status": False, "message": "Задание не обнаружено"}
            )
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"status": True, "message": "Время изменено"}
            )