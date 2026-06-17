from fastapi import FastAPI,Depends,HTTPException
import uvicorn
from pydantic import BaseModel,Field
from utils import *
from database import get_session, Session,Link
from datetime import datetime,timedelta
from sqlmodel import select
from fastapi.responses import RedirectResponse

app = FastAPI()

class LifeTime(BaseModel):
     hours: int = Field(default=0,ge=0,le=23,description="Часы (0-23)")
     minutes: int = Field(default=0,ge=0,le=59,description="Минуты (0-59)")  

     def to_timedelta(self):
          return timedelta(hours=self.hours,minutes=self.minutes)


class URLData(BaseModel):
    link: str
    lifeTime: LifeTime = Field(description="Время жизни ссылки")


class ShortenRequest(URLData):
     custom_code: str = None


@app.post("/shorten")
def shorten(data: URLData, session:Session = Depends(get_session)):#endpoint
        short_code = generate_short_code()
        short_link = f"http://127.0.0.1:8000/s/{short_code}"
        new_link = Link(link=data.link,short=short_code,created_at=datetime.now(),expires_at=datetime.now()+data.lifeTime.to_timedelta())

        statement = select(Link).where(Link.short==data.link)
        ans = session.exec(statement).first()
        if not ans: 
             statement = select(Link).where(Link.link==data.link)
             ans = session.exec(statement).first()
             if ans:
                   short_link = f"http://127.0.0.1:8000/s/{ans.short}"
             else:
                session.add(new_link)
                session.commit()
             return {"short link": short_link}
        return HTTPException(status_code=409,detail={"error": "Такой код уже занят!"})
        

@app.post("/shorten_pro")
def shorten_pro(data:ShortenRequest,session:Session = Depends(get_session)):
       short_link = f"http://127.0.0.1:8000/s/{data.custom_code}"
    
       new_link = Link(link=data.link,short=data.custom_code,created_at=datetime.now(),expires_at=datetime.now()+data.lifeTime.to_timedelta())
       statement = select(Link).where(Link.short==data.custom_code)
       ans = session.exec(statement).first()
       if not ans: 
            session.add(new_link)
            session.commit()
            return {"custom short link": short_link}
       return HTTPException(status_code=409,detail={"error": "Такой код уже занят!"})
        

@app.get("/s/{short_code}")
def get_link(short_code, session:Session = Depends(get_session)):
     statement = select(Link).where(Link.short == short_code)
     r = session.exec(statement).first()
     if r.expires_at<datetime.now():
          statement = session.delete(r)
          session.commit()
          return HTTPException(status_code=410,detail={"error":"Время жизни ссылки истекло!"})
     
     r.clicks+=1
     session.commit()
     return RedirectResponse(url=r.link,status_code=302)

@app.get("/links")
def links(session: Session = Depends(get_session)):
     statement = select(Link)
     ans = session.exec(statement).all()
     return ans


@app.get("/s/{short_code}/stats")
def get_stats(short_code, session:Session = Depends(get_session)):
     statement = select(Link).where(Link.short == short_code)
     r = session.exec(statement).first()
     if not r: 
          return HTTPException(status_code=404,detail={"error":"Ссылка не найдена!"})
    
     return {"long_url": r.link, "clicks": r.clicks}

    
if __name__=="__main__":
    uvicorn.run("main:app",host="0.0.0.0",port=8000,reload=True,workers=1)