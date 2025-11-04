from fastapi import status, HTTPException
import schemas, model, hashing
from sqlalchemy.orm import Session


def create_User(request: schemas.User, db: Session):
    new_user = model.User(
        name=request.name,
        email=request.email.lower(),
        password=hashing.Hash.bcrypt(request.password),
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def see_user(id: int, db: Session):
    user = db.query(model.User).filter(model.User.id == id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {id} not Available",
        )
    return user
