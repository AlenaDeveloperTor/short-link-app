from fastapi import FastAPI,Depends
import uvicorn
from pydantic import BaseModel
from utils import *
from database import get_session, Session,Link
from datetime import datetime
from sqlmodel import select

app = FastAPI()

class URLData(BaseModel):
    link: str

@app.post("/shorten")
def shorten(data: URLData, session:Session = Depends(get_session)):#endpoint
        short_code = generate_short_code()
        short_link = f"http://127.0.0.1:8000/s/{short_code}"

        new_link = Link(link=data.link,short=short_code,created_at=datetime.now())
        session.add(new_link)
        session.commit()
        return {"short": short_link}


@app.get("/s/{short_code}")
def get_link(short_code, session:Session = Depends(get_session)):
     statement = select(Link).where(Link.short == short_code)
     r = session.exec(statement).first()
     return {"link": r.link}


if __name__=="__main__":
    uvicorn.run("main:app",host="0.0.0.0",port=8000,reload=True,workers=1)