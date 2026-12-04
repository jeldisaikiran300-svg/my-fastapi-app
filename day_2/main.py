from fastapi import FastAPI
from enum import Enum

app = FastAPI()

# @app.get("/items/{items_id}")
# def sample(items_id : int):
#     return {"message" : f"Your are looking  for items_id : {items_id}"}

# @app.get("/books/{books_id}")
# def books(books_id : int):
#     return {"book_id" : {books_id},"message" : f"Your are selected book {books_id}"}

# @app.get("/user/{user_name}")
# def user(user_name : str):
#     return {"user_name" : user_name}

# @app.get("/user/{user_name}/age/{user_age}")
# def user(user_name : str,user_age : int):
    # return {"user_name" : user_name , "user_age" : user_age}


# @app.get("/books/popular")
# def books_p():
#     return {"message" : "There are popular books"}

# @app.get("/books/{book_id}")
# def books(book_id : int):
#     return {"book_id" : book_id}

# class Cars_names(str,Enum):
#     toyata = "toyata"
#     honda = "honda"
#     herohonda = "herohonda"

# @app.get("/cars_name/{cars_names}")
# def cars(cars_names : Cars_names):
#     if cars_names is Cars_names.toyata:
#         return {"car_name" : cars_names , "message" : "good for family"}

        

        

    

# ----------------------------------

# def full_name(first_name : str,last_name : str):
#     full_name = first_name.title() + " " + last_name.title()
#     return full_name

# print(full_name("sai","kiran"))

# class person:
#     def  __init__(self,name):
#         self.name = name

# def some_name(person_name:person):
#     return person_name.name