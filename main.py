from fastapi import FastAPI , Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pymongo import MongoClient


app = FastAPI()
con = MongoClient("mongodb+srv://kaushal:kaushal123@cluster0.tabjmvb.mongodb.net/")



@app.get('/',response_class=HTMLResponse)
async def read(request: Request):
        docs = con.notes.notes.find({})
        newDocs= []
        for doc in docs:
            newDocs.append({
                "id": doc["_id"],
                "notes": doc["notes"]
            })
        return templates.TemplateResponse('index.html', {'request': request, "newDocs": newDocs})



@app.get('/items/{item_id}')
def read_item(item_id: int):
    return {"item_id": item_id}