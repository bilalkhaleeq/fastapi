"""
This file demonstrates a COMPLETE CRUD REST API using FastAPI.

Key Teaching Goals:
1. Understand how REST maps to HTTP methods
2. Understand request validation using Pydantic
3. Understand response models
4. Understand path parameters
5. Understand how FastAPI executes code internally
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

# -------------------------------------------------------------------
# 1️⃣ Create the FastAPI application object
# -------------------------------------------------------------------
"""
FastAPI() creates the ASGI application.

Think of this as:
- The entry point of your API
- The object that holds routes, middleware, docs, etc.

Uvicorn runs THIS object.
"""
app = FastAPI(title="CRUD Demo API", version="1.0.0")

# -------------------------------------------------------------------
# 2️⃣ Define the DATA MODEL (Pydantic Schema)
# -------------------------------------------------------------------
"""
Pydantic models define:
- What data the client MUST send
- How FastAPI validates incoming JSON
- How automatic documentation is generated

IMPORTANT:
This is NOT a database model.
This is a REQUEST / RESPONSE contract.
"""

class Item(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool = True  # default value

# -------------------------------------------------------------------
# 3️⃣ Fake Database (In-Memory Storage)
# -------------------------------------------------------------------
"""
We use a simple list to simulate a database.

WHY?
- Keeps focus on REST mechanics
- No ORM distraction
- Easy to reason about for students

LIMITATION:
- Data resets when server restarts
"""
items_db: List[Item] = []

@app.get("/")
def read_root():    
    return {"message": "Welcome to the CRUD Demo API!"}

# -------------------------------------------------------------------
# 4️⃣ CREATE → POST /items
# -------------------------------------------------------------------
@app.post("/items", response_model=Item)
def create_item(item: Item):
    """
    CREATE operation.

    HTTP Method: POST
    URL: /items

    Execution Flow:
    1. Client sends JSON
    2. FastAPI validates JSON using Item schema
    3. If valid → function executes
    4. Item is added to in-memory list
    5. Response is returned as JSON

    REST Rule:
    POST creates a new resource.
    """

    # Check for duplicate ID
    for existing_item in items_db:
        if existing_item.id == item.id:
            raise HTTPException(
                status_code=400,
                detail="Item with this ID already exists"
            )

    items_db.append(item)
    return item

# -------------------------------------------------------------------
# 5️⃣ READ ALL → GET /items
# -------------------------------------------------------------------
@app.get("/items", response_model=List[Item])
def get_all_items():
    """
    READ operation (collection).

    HTTP Method: GET
    URL: /items

    REST Rule:
    GET retrieves resources and MUST NOT modify state.
    """

    return items_db

# -------------------------------------------------------------------
# 6️⃣ READ ONE → GET /items/{item_id}
# -------------------------------------------------------------------
@app.get("/items/{item_id}", response_model=Item)
def get_single_item(item_id: int):
    """
    READ operation (single resource).

    Path Parameter:
    - item_id is extracted from the URL

    FastAPI automatically:
    - Converts it to int
    - Validates it
    """

    for item in items_db:
        if item.id == item_id:
            return item

    # If not found → return proper REST error
    raise HTTPException(
        status_code=404,
        detail="Item not found"
    )

# -------------------------------------------------------------------
# 7️⃣ UPDATE → PUT /items/{item_id}
# -------------------------------------------------------------------
@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, updated_item: Item):
    """
    UPDATE operation.

    HTTP Method: PUT
    URL: /items/{item_id}

    REST Rule:
    PUT replaces the entire resource.
    """

    for index, item in enumerate(items_db):
        if item.id == item_id:
            items_db[index] = updated_item
            return updated_item

    raise HTTPException(
        status_code=404,
        detail="Item not found"
    )

# -------------------------------------------------------------------
# 8️⃣ DELETE → DELETE /items/{item_id}
# -------------------------------------------------------------------
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    """
    DELETE operation.

    HTTP Method: DELETE
    URL: /items/{item_id}

    REST Rule:
    DELETE removes the resource.
    """

    for index, item in enumerate(items_db):
        if item.id == item_id:
            items_db.pop(index)
            return {"message": "Item deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Item not found"
    )
