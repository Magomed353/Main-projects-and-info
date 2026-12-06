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

@app.post("/change_description")
async def change_description(task_id, description,  auth_status = Depends(authorization)):
    return await TaskService.change_description(task_id, description)

@app.get("/get_tasks")
async def get_tasks(login ,auth_status = Depends(authorization)):
    return await TaskService.get_tasks(login)

@app.get("/get_task")
async def get_task(task_id, login ,auth_status = Depends(authorization)):
    return await TaskService.get_task(task_id, login)

@app.post("/create_tasks")
async def create_task(task: TaskSchema , login, auth_status = Depends(authorization)):
    return await TaskService.create_task(task, login)




реализовал получение одной задачи, изминение описания, починил получение всех
задач. Вопрос с авторизацией не решён.