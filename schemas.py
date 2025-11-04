from pydantic import BaseModel,EmailStr
from typing import List, Optional


class Blog(BaseModel):
    title: str
    body: str


class User(BaseModel):
    name: str
    email: EmailStr
    password: str


class ShowUser(BaseModel):
    name: str
    email: EmailStr

    class Config:
        from_attributes = True


class ShowBlog(BaseModel):
    title: str
    body: str

    class Config:
        from_attributes = True


class ShowUserwithBlog(BaseModel):
    name: str
    email: EmailStr
    blogs: List[ShowBlog]

    class Config:
        from_attributes = True


class ShowBlogwithUser(BaseModel):
    title: str
    body: str
    creator: ShowUser

    class Config:
        from_attributes = True


class Login(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None
