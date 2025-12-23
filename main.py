from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Site, UPS

app = FastAPI()

engine = create_engine("sqlite:///database.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)

Base.metadata.create_all(bind=engine)

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    db = SessionLocal()
    sites = db.query(Site).all()
    return templates.TemplateResponse("add_site.html", {
        "request": request,
        "sites": sites
    })


@app.post("/add-site")
def add_site(name: str = Form(...), region: str = Form(...), notes: str = Form("")):
    db = SessionLocal()
    site = Site(name=name, region=region, notes=notes)
    db.add(site)
    db.commit()
    return RedirectResponse("/", status_code=303)


@app.post("/add-ups")
def add_ups(
    site_id: int = Form(...),
    model: str = Form(...),
    capacity: str = Form(...),
    serial: str = Form(...)
):
    db = SessionLocal()
    ups = UPS(
        site_id=site_id,
        model=model,
        capacity=capacity,
        serial_number=serial
    )
    db.add(ups)
    db.commit()
    return RedirectResponse("/", status_code=303)
