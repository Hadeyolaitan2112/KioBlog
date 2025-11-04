from fastapi import Depends, APIRouter, status
import schemas, token_auth
from database import get_db
from sqlalchemy.orm import Session
from repository import blog

router = APIRouter(prefix="/blogs", tags=["Blogs"])


@router.get("/", response_model=list[schemas.ShowBlogwithUser])
def get_all_blog(
    db: Session = Depends(get_db), user_id: str = Depends(token_auth.get_user_id)
):
    return blog.get_all(db, user_id)


@router.get("/public", response_model=list[schemas.ShowBlogwithUser])
def get_public_blog(
    db: Session = Depends(get_db), user_id: str = Depends(token_auth.get_user_id)
):
    return blog.get_public_blog(db, user_id)


@router.post("/", status_code=status.HTTP_201_CREATED)
def create(
    request: schemas.Blog,
    db: Session = Depends(get_db),
    user_id: str = Depends(token_auth.get_user_id),
):
    return blog.create(request, db, user_id)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def destroy(
    id, db: Session = Depends(get_db), user_id: str = Depends(token_auth.get_user_id)
):
    return blog.destroy(db, id, user_id)


@router.put("/{id}", status_code=status.HTTP_202_ACCEPTED)
def update(
    id,
    request: schemas.Blog,
    db: Session = Depends(get_db),
    user_id: str = Depends(token_auth.get_user_id),
):
    return blog.update(id, db, user_id)


@router.get("/{id}", status_code=200, response_model=schemas.ShowBlogwithUser)
def show(id, db: Session = Depends(get_db), user_id: str = Depends(token_auth.get_user_id)):
    return blog.show(id, db, user_id)
