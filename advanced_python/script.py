
from fastapi import FastAPI, status
from enum import Enum

app = FastAPI()

items = {}

@app.get('/')
def read_root():
  return {"message": "Welcome to FastAPI!"}
items = {}

@app.get('/items/')
def list_items():
    return items

@app.get('/items/{item_id}')
def get_item(item_id: int):
    return items.get(item_id, {"error": "Item not found"})

@app.post('/items/{item_id}')
def create_item(item_id: int, item: dict):
    items[item_id] = item
    return {"message": "Item created", "item": item}

@app.put('/items/{item_id}')
def update_item(item_id: int, item: dict):
    if item_id not in items:
        return {"error": "Item not found"}
    items[item_id] = item
    return {"message": "Item updated", "item": item}

@app.delete('/items/{item_id}')
def delete_item(item_id: int):
  if item_id in items:
    del items[item_id]
    return {"message": "Item deleted"}
  return {"error": "Item not found"}


class ParticipantlName(str, Enum):
     participant1 = 'Buntu'
     participant2 = 'Christian'
     participant3 = 'Rohan'
     participant4 = 'Tiyani'
     participant5 = 'Yashren'

@app.get('/participant/{participant_name}')
def get_model(participant_name: ParticipantlName):
     return {"number": participant_name, "message": f"You selected {participant_name.value} who has code {participant_name.name}"}

@app.post('/users/', status_code=status.HTTP_201_CREATED)
def create_user(user: dict):
     return {"message": "User created successfully!", "user": user}