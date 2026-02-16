from fastapi import APIRouter, FastAPI, Request
from models.note import Notes
from config.db import con
from schemas.note import noteConverter,notesConverter
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates


Note = APIRouter()
templates = Jinja2Templates(directory="templates")

@Note.get("/", response_class=HTMLResponse )
async def index(request: Request):
    docs = con.notes.notes.find({})
    newDocs = []
    for item in docs:
        newDocs.append({
            "id": item["_id"],
            "title": item["title"],
            "desc": item["desc"],
            "important": item["important"]
        })
    return templates.TemplateResponse("index.html", {"request": request, "newDocs": newDocs})

@Note.post("/", response_class=HTMLResponse)
async def create_item(request: Request):
    form = await request.form()
    formDict = dict(form)

    formDict["important"] = "important" in formDict
    note = con.notes.notes.insert_one(formDict)

    # Fetching notes again
    docs = con.notes.notes.find({})
    newDocs = []
    for item in docs:
        newDocs.append({
            "id": item["_id"],
            "title": item["title"],
            "desc": item["desc"],
            "important": item["important"]
        })

    return templates.TemplateResponse("index.html",{"request": request,"newDocs": newDocs,"success": True})
