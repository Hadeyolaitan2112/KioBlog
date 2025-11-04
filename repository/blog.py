from fastapi import status, HTTPException
import schemas, model
from sqlalchemy.orm import Session


def get_all(db: Session, user_id: str):
    blogs = db.query(model.Blog).filter(model.Blog.user_id == user_id).all()
    return blogs


def get_public_blog(db: Session, user_id: str):
    blogs = db.query(model.Blog).filter(model.Blog.user_id != user_id).all()
    return blogs


def create(request: schemas.Blog, db: Session, user_id: str):
    new_blog = model.Blog(title=request.title, body=request.body, user_id=user_id)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog


def destroy(db, id: int, user_id: str):
    blog = (
        db.query(model.Blog)
        .filter(model.Blog.id == id, model.Blog.user_id == user_id)
        .first()
    )
    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} not found"
        )
    db.delete(blog)
    db.commit()
    return "done"


def update(id: int, request: schemas.Blog, db: Session, user_id: str):
    blog = (
        db.query(model.Blog)
        .filter(model.Blog.id == id, model.Blog.user_id == user_id)
        .first()
    )
    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} not found"
        )
    blog.title = request.title
    blog.body = request.body
    db.commit()
    return "updated "


def show(id: int, db: Session, user_id: str):
    blog = (
        db.query(model.Blog)
        .filter(model.Blog.id == id, model.Blog.user_id == user_id)
        .first()
    )
    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog with id {id} is not available",
        )

    return blog
