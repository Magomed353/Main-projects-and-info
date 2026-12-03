from  fastapi import FastAPI, status, Depends, HTTPException
from fastapi.responses import JSONResponse
from  ..Model.domain.aut_service import auth_service
from  ..Model.domain.task_service import TaskService
from ..Model.domain.model import UserSchema, TaskSchema
from pydantic import BaseModel

app = FastAPI()

@app.post("/registration")
async def registration(user: UserSchema):
    return await auth_service.registration(user.login, user.password_hash)

@app.post("/authentification")
async def authentification(data: UserSchema):
    return await auth_service.authentification(data)

@app.post("/authorization")
async def authorization(jwt_token):
    return await auth_service.authorization(jwt_token)

@app.get("/get_tasks")
async def get_tasks(login ,auth_status = Depends(authorization)):
    result = await TaskService.get_tasks(login)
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

@app.post("/create_tasks")
async def create_task(task: TaskSchema , login, auth_status = Depends(authorization)):
    return await TaskService.create_task(task, login)

# реализовал функцию в бд для получения всех значений в базе данных,
# перебросил её через TaskService и связал с get_tasks
# осталось определить исключение
# также исключение надо прописать для всех моментов отказа в доступе или 
# появлении ошибки, но этот момент нужно изучить, что правильней использовать
# JSONResponse или HTTPException