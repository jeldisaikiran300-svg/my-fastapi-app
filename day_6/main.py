# from fastapi import FastAPI,HTTPException,status
# from pydantic import BaseModel

# app = FastAPI()

# fake_db = {1:"Clean code" ,2 :"The Pragmatic Programmer"}

# @app.post("/books/")
# def book(title : str):
#     new_id = len(fake_db) + 1
#     fake_db[new_id] = title
#     return {"message" : "it is created" , "New_id" : new_id , "title" : title}


# @app.get("/books/{book_id}")
# def bookid(book_id : int):
#     if book_id not in fake_db:
#         raise HTTPException(
#             status_code = status.HTTP_404_NOT_FOUND,
#             detail = f"Book with id {book_id} does not exist"
#         )
#     return {"book_id" : book_id , "title" : fake_db[book_id]}

# Next Task 🎯
# Write an endpoint that searches for an item in a dictionary:

# Python

# # Use this database:
# items_db = {"laptop": 1200, "phone": 800, "headphones": 150}
# Requirements:

# Import HTTPException and status from fastapi.
# Create a GET endpoint: /items/{item_name}
# Check if item_name is in items_db:
# If it IS in items_db: return {"name": item_name, "price": items_db[item_name]}
# If it is NOT in items_db: raise HTTPException with status status.HTTP_404_NOT_FOUND and detail "Item not found".

# from fastapi import FastAPI,HTTPException,status
# from pydantic import BaseModel

# app = FastAPI()

# items_db = {"laptop": 1200, "phone": 800, "headphones": 150}

# class itemd(BaseModel):
#     name : str
#     price : int

# @app.post("/items",status_code=status.HTTP_201_CREATED)
# def post_items(item : itemd):
#     items_db[item.name] = item.price
#     return {"message" : "it is created" , "name" : item.name , "price" : item.price}

# @app.get("/items/{item_name}")
# def items(item_name : str):
#     if item_name not in items_db:
#         raise HTTPException(
#             status_code = status.HTTP_404_NOT_FOUND,
#             detail = f"item not found"
#         )
#     return {"name" : item_name , "price" : items_db[item_name] }

