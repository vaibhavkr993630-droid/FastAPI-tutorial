from fastapi import FastAPI,status,HTTPException,Request
from fastapi import Header,Depends
from pydantic import BaseModel
from fastapi.responses import JSONResponse
import time

app = FastAPI()

"""
TODOO MANAGEMENT
"""

# class User(BaseModel):
#     id:int
#     title:str
#     state:bool

# listt=[]

# @app.post("/todo")
# def create_user(user:User): 
#     listt.append(user)
#     return  (user.id,"created")

# @app.get("/todo")
# def getting_data():
#     return listt

# @app.get("/todo/{user_id}")
# def filter(user_id:int):
#     for index,userr in enumerate(listt):
#         if userr.id==user_id:
#             return listt[index]
#     return ("user not found")

# @app.put("/todo/{user_id}")
# def update(user_id:int,new_data:User):
#     for index,user in enumerate(listt):
#         if user.id==user_id:
#             listt[index]=new_data
#             return new_data

# @app.delete("/todo/{user_id}")
# def deletee(user_id:int):
#     for index,user in enumerate(listt):
#         if(user.id==user_id):
#             listt.pop(index)
#             return {"user is deleted"}


"""
EXCEPTION HANDLING###
"""
# @app.get("/users/{user_id}",status_code=status.HTTP_200_OK)
# def get_user(user_id: int):
#     if user_id != 1:
#         raise HTTPException(
#             status_code=404,
#             detail="User not found"
#         )
#     return{
#         "id":1,
#         "user_name":"Mohit"
#     }

"""
Custom Exception & Global Exception Handler
"""
# class UserNotMatch(Exception):
#     def __init__(self,user_id:int):
#         self.user_id=user_id

# @app.exception_handler(UserNotMatch)
# async def xyz(request:Request,exc:UserNotMatch):
#     return JSONResponse(
#         status_code=404,
#         content={
#             "detail": f"User {exc.user_id} not found"
#         }
#     )

# @app.delete("/users/{user_id}")
# def deletion(user_id:int):
#     if user_id!=1:
#         raise UserNotMatch(user_id)
#     else:
#         return{
#             "Deleted":f"user with id {user_id}"
#         }

"""
Dependency Function (Authentication)
"""
# def verify_token(token: str = Header(None)):
#     """
#     Reads the 'token' header from the request.
#     If the token is invalid, raise an exception.
#     Otherwise, return authenticated user data.
#     """

#     if token != "mysecrettoken":
#         raise HTTPException(
#             status_code=401,
#             detail="Unauthorized"
#         )

#     return {
#         "user": "Authorized User"
#     }

# @app.get("/secure-data")
# def secure_data(user=Depends(verify_token)):
#     """
#     FastAPI first executes verify_token().
#     The returned value is injected into 'user'.
#     """

#     return {
#         "message": "Secure data accessed",
#         "user": user
#     }

"""
Middleware
"""
# @app.middleware("http")
# async def log_time(request: Request, call_next):

#     print("Request Started")

#     start = time.time()

#     response = await call_next(request)   # Calls the actual route

#     end = time.time()

#     print(f"Time Taken: {end-start}")

#     return response


# @app.get("/")
# def home():
#     return {"msg":"Hello"}


