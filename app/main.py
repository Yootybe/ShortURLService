from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel

from .database import Base, engine, get_db
from .models import Link
from .utils import generate_short_id

app = FastAPI()

Base.metadata.create_all(bind=engine)

class ShortenRequest(BaseModel):
    url: str

@app.post("/shorten")
def shorten_url(request: ShortenRequest, db: Session = Depends(get_db)):
    short_id = generate_short_id()

    while db.query(Link).filter(Link.short_id == short_id).first():
        short_id = generate_short_id()

    link = Link(short_id = short_id, original_url = request.url)
    db.add(link)
    db.commit()
    db.refresh(link)

    return {"short_id": link.short_id}

@app.get("/{short_id}")
def redirect(short_id: str, db: Session = Depends(get_db)):
    link = db.query(Link).filter(Link.short_id == short_id).first()
    if not link:
        raise HTTPException(status_code = 404, detail = "Link not found")

    link.clicks += 1
    db.commit()
    return RedirectResponse(link.original_url)

@app.get("/stats/{short_id}")
def get_stats(short_id: str, db: Session = Depends(get_db)):
    link = db.query(Link).filter(Link.short_id == short_id).first()
    if not link:
        raise HTTPException(status_code = 404, detail = "Link not found")

    return {"url": link.original_url, "clicks": link.clicks}