from fastapi import FastAPI
from model import Base
from database import engine

from router import blogs,users,authentication






Base.metadata.create_all(engine)
app = FastAPI()


app.include_router(authentication.router)
app.include_router(blogs.router)
app.include_router(users.router)

#def get_db():
    #db = SessionLocal()
    #try:
        #yield db
    #finally:
       # db.close()









    

#@app.get('/blog',response_model=list[schemas.ShowBlogwithUser],tags=['Blogs'])
#def get_all_blog(db: Session= Depends(get_db)):
    #blogs = db.query(model.Blog).all()
    #return blogs








     