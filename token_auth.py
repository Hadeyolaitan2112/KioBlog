
import os
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer

from jose import ExpiredSignatureError, JWTError, jwt
from dotenv import load_dotenv

from datetime import datetime, timedelta, timezone

load_dotenv()
SECRET_KEY = os.environ.get("SECRET_KEY")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES =  int(os.environ.get("ACCESS_TOKEN_EXPIRE_MINUTES"))

security_bearer = HTTPBearer()


def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encode_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encode_jwt


def decode_token(token: str):

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload

    except (ExpiredSignatureError, JWTError) as e:

        raise HTTPException(status_code=400, detail="Token has expired")


def get_user_id(credentials: HTTPBearer = Depends(security_bearer)) -> str:
    """Get JWT claims from requestContext"""

    token = credentials.credentials  # type: ignore

    payload = decode_token(token)

    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid token")

    return user_id



