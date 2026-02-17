from fastapi import APIRouter, FastAPI, Request
from models.note import Notes
from config.db import con
from schemas.note import noteConverter,notesConverter
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from bson import ObjectId

Note = APIRouter()
templates = Jinja2Templates(directory="templates")

def get_notes():
    docs = con.notes.notes.find({})
    newDocs = []
    for item in docs:
        newDocs.append({
            "id": str(item["_id"]),
            "title": item["title"],
            "desc": item["desc"],
            "important": item["important"]
        })
    return newDocs

@Note.get("/", response_class=HTMLResponse )
async def index(request: Request):
    docs = con.notes.notes.find({})
    newDocs = get_notes()
    return templates.TemplateResponse("index.html", {"request": request, "newDocs": newDocs})

@Note.post("/", response_class=HTMLResponse)
async def create_note(request: Request):
    form = await request.form()
    formDict = dict(form)

    formDict["important"] = "important" in formDict
    note = con.notes.notes.insert_one(formDict)

    # Fetching notes again

    newDocs = get_notes()
    return templates.TemplateResponse("index.html",{"request": request,"newDocs": newDocs,"success": True})

@Note.post("/update/{note_id}", response_class=HTMLResponse)
async def update_note(note_id, request:Request):
    form = await request.form()
    formDict = dict(form)
    formDict["important"] = "important" in formDict

    con.notes.notes.update_one(
        {"_id": ObjectId(note_id)},
        {"$set": {
            "title": formDict.get("title",""),
            "desc": formDict.get("desc",""),
            "important": formDict["important"]
        }}
    )

    newDocs = get_notes()
    return templates.TemplateResponse("index.html",{"request": request,"newDocs": newDocs, "updated": True})

@Note.post("/delete/{note_id}",response_class=HTMLResponse)
def delete_note(note_id, request:Request):
    con.notes.notes.delete_one({"_id": ObjectId(note_id)})
    newDocs = get_notes()
    return templates.TemplateResponse("index.html", {"request": request, "newDocs": newDocs, "deleted": True})