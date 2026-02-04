from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_FILE = "notes.json"

class Note(BaseModel):
    title: str
    content: str

def load_notes():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_notes(notes):
    with open(DATA_FILE, "w") as f:
        json.dump(notes, f, indent=2)

@app.get("/notes")
def get_notes():
    return load_notes()

@app.post("/notes")
def add_note(note: Note):
    notes = load_notes()
    new_note = {
        "id": len(notes) + 1,
        "title": note.title,
        "content": note.content
    }
    notes.append(new_note)
    save_notes(notes)
    return new_note

@app.put("/notes/{note_id}")
def update_note(note_id: int, note: Note):
    notes = load_notes()
    for n in notes:
        if n["id"] == note_id:
            n["title"] = note.title
            n["content"] = note.content
            break
    save_notes(notes)
    return {"message": "Updated"}

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    notes = load_notes()
    notes = [n for n in notes if n["id"] != note_id]
    save_notes(notes)
    return {"message": "Deleted"}
