from  fastapi import FastAPI, status, Depends, HTTPException
from fastapi.responses import JSONResponse
from  ..Model.domain.aut_service import auth_service
from  ..Model.domain.task_service import TaskService
from ..Model.domain.model import UserSchema, TaskSchema
from pydantic import BaseModel, FutureDatetime

app = FastAPI()

@app.post("/registration")
async def registration(user: UserSchema):
    return await auth_service.registration(user.login, user.password_hash)

@app.post("/authentification")
async def authentification(data: UserSchema):
    return await auth_service.authentification(data)

@app.post("/authorization")
async def authorization(jwt_token, login):
    return await auth_service.authorization(jwt_token, login)

@app.patch("/change_description")
async def change_description(task_id, description, login,   auth_status = Depends(authorization)):
    return await TaskService.change_description(task_id, description)

@app.patch("/change_title")
async def change_title(task_id, title, login, autu_status = Depends(authorization)):
    return await TaskService.change_title(task_id, title)

@app.patch("/change_start_time")
async def change_start_time(start_time : FutureDatetime, task_id, login, auth_status = Depends(authorization)):
    return await TaskService.change_start_time(task_id, start_time)

@app.patch("/change_end_time")
async def change_end_time(end_time : FutureDatetime, task_id, login, auth_status = Depends(authorization)):
    return await TaskService.change_end_time(task_id, end_time)

@app.get("/get_tasks")
async def get_tasks(login ,auth_status = Depends(authorization)):
    return await TaskService.get_tasks(login)

@app.get("/get_task")
async def get_task(task_id, login ,auth_status = Depends(authorization)):
    return await TaskService.get_task(task_id, login)

@app.post("/create_tasks")
async def create_task(task: TaskSchema, login, auth_status = Depends(authorization)):
    return await TaskService.create_task(task, login)

# починил авторизацию, теперь она сопостовляет логин который пользователь получает при
# аутентификации. Реализовал изменение названия, и начал делать функцию по изменению 
# времени в задаче. Также оказалось что для ВСЕХ вводимых данных можно описывать 
# модели данных через pydantic 