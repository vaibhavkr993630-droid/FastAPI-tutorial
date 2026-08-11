
"""
Database Integration using SQLAlchemy (FastAPI + SQLite)
"""
# ==========================================================
# Step 1: Import Required Libraries
# ==========================================================
from fastapi import FastAPI, Depends,HTTPException
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import sessionmaker, declarative_base, Session

# ==========================================================
# Step 2: Create FastAPI Application
# ==========================================================
app = FastAPI()

# ==========================================================
# Step 3: Configure SQLite Database
# ==========================================================
# SQLite stores data inside a file named todo.db.
# If the file does not exist, SQLite creates it automatically.
DATABASE_URL = "sqlite:///./todo.db"
#todo is just db name,we can  write expense.db

# ==========================================================
# Step 4: Create Database Engine
# ==========================================================
# Engine is responsible for connecting Python with SQLite.
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# ==========================================================
# Step 5: Create Session Factory
# ==========================================================
# Every request will receive its own database session.
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# ==========================================================
# Step 6: Create Base Class
# ==========================================================
# Every database model (table) will inherit from Base.
Base = declarative_base()

# ==========================================================
# Step 7: Create Database Model (Table)
# ==========================================================
# This Python class represents the "todos" table.
class Todo(Base):

    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    completed = Column(Boolean)

# ==========================================================
# Step 8: Create Table in Database
# ==========================================================
# SQLAlchemy keeps every class which inherits from Base in memory
# and create_all creates all those classes(here only todo)
Base.metadata.create_all(bind=engine)

# ==========================================================
# Step 9: Dependency Injection (Database Session)
# ==========================================================
# FastAPI automatically provides one database session
# to every route that requires it.
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


"""
CRUD operationusing Database
"""
# This route queries the Todo table and returns all records.
@app.post("/todos")
def create(title:str,completed:bool=False,db:Session=Depends(get_db)):
    todo=Todo(title=title,completed=completed)  #each user will be object of the Class(Todo) isliye aise call kiya
    db.add(todo) #add() is a method to add entries in database
    db.commit() # Save changes to database
    db.refresh(todo) #refresh() takes the object i.e todo not class i.e Todo
    return{
        "message":"User created successfully",
        "data":todo
    }

@app.get("/todos")
def fetch(db:Session=Depends(get_db)):
    todo=db.query(Todo).all()
    return{
        "message":"data fetched successfully",
        "data":todo
    }

@app.get("/todos/{todo_id}")
def specific_fetch(todo_id:int,db:Session=Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==todo_id).first()
    if todo:
        return{
            "message":"data fetched successfully",
            "data":todo
        }
    raise HTTPException(
        detail="User not found",
        status_code=404
    )

@app.put("/todos/{todo_id}")
def update(todo_id: int, title: str, completed: bool, db: Session = Depends(get_db)):

    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    todo.title = title
    todo.completed = completed

    db.commit()
    db.refresh(todo)

    return {
        "message": "User updated successfully",
        "data": todo
    }

@app.delete("/todos/{todo_id}")
def delete(todo_id: int, db: Session = Depends(get_db)):

    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    # Delete object from database
    db.delete(todo)

    # Save changes
    db.commit()

    return {
        "message": "User deleted successfully"
    }