from fastapi import Depends, APIRouter, status, HTTPException
import schemas, model, hashing,token_auth
from database import get_db
from sqlalchemy.orm import Session
from repository import users

router = APIRouter(prefix="/Users", tags=["Users"])


@router.post("/", response_model=schemas.ShowUserwithBlog)
def create_user(request: schemas.User, db: Session = Depends(get_db)):
    return users.create_User(request, db)


@router.get("/{id}", response_model=schemas.ShowUserwithBlog)
def get_user(id: int, db: Session = Depends(get_db)):
    return users.see_user(id, db)


@router.get("/", response_model=schemas.ShowUserwithBlog)
def get_profile( db: Session = Depends(get_db),user_id:str=Depends(token_auth.get_user_id)):
    return users.see_user(user_id, db)
