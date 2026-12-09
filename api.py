from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

import main


app = FastAPI(title="Personal Knowledge Assistant API")
main.setup_database()

STATIC_DIR = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


class NoteCreate(BaseModel):
    content: str


@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/notes")
def read_notes():
    notes = main.get_notes()
    return [
        {"id": note_id, "content": content}
        for note_id, content in notes
    ]


@app.post("/notes", status_code=201)
def create_note(note: NoteCreate):
    content = note.content.strip()

    if not content:
        raise HTTPException(status_code=400, detail="Note cannot be empty.")

    main.add_note_to_database(content)
    return {"message": "Note added successfully", "content": content}


@app.delete("/notes/{note_id}")
def remove_note(note_id: int):
    notes = main.get_notes()

    if not any(existing_id == note_id for existing_id, _ in notes):
        raise HTTPException(status_code=404, detail="Note not found.")

    main.delete_note_from_database(note_id)
    return {"message": "Note deleted successfully", "id": note_id}