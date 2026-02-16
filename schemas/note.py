def noteConverter(item) -> dict:
    return {
        "_id": str(item["_id"]),
        "title": (item["title"]),
        "desc": item["desc"],
        "important": item["important"]
    }

def notesConverter(items) -> list:
        return [noteConverter(item) for item in items]