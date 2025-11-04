from fastapi import Depends, APIRouter, status, HTTPException
import schemas, model, token_auth
from database import get_db
from sqlalchemy.orm import Session
from hashing import Hash

router = APIRouter(tags=["Authentication"])


@router.post("/login",response_model=schemas.Token)
def login(request: schemas.Login, db: Session = Depends(get_db)):
    user = db.query(model.User).filter(model.User.email == request.email.lower()).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Credentials"
        )
    if not Hash.verify(user.password, request.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Credentials"
        )

    access_token = token_auth.create_access_token(data={"sub":str(user.id)})
    return {"access_token": access_token, "token_type": "bearer"}
