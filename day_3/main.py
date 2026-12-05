# from fastapi import FastAPI
# from enum import Enum

# app = FastAPI()

# Simple code 
# @app.get("/")
# def something_f():
#     return {"message" : "Welcome the Fastapi"}


# Adding the parameter
# @app.get("/book/{book_id}")
# def book_api(book_id : int):
#     return {"books" : f"You choose book id is {book_id}"}


# f that feels easy, try adding a second route that uses two path parameters:
# Path: /users/{username}/age/{age} (where age is an integer int)
# Return: {"user": username, "age": age}

# @app.get("/users/{username}/age/{age}")
# def user_age(username : str , age : int):
    # return {"user" : username , "age" : age}


# adding user_name and also adding user_name and also user_age work both

# @app.get("/user/{user_name}")
# def user_name(user_name : str):
#     return {f"The user name is : {user_name}"}

# @app.get("/user/{user_name}/age/{user_age}")
# def user_name_age(user_name : str , user_age : int):
#     return {"The name is" : user_name ,"The age is ": user_age}    


# Concept 2: Order Matters in FastAPI!
# Imagine you have two endpoints:

# One for any user by ID: /users/{user_id}

# @app.get("/users/{user_id}")
# def user_id(user_id : int):
#     return {"user_id" : user_id}

# One for the current user: /users/me

# error : 422 Unprocessable Content  because of the order while accessing the "/users/me" why it works because "fix path" 

# @app.get("/users/me")
# def users():
#     return {"message" : "its You...."}

# changing the order we can achive it ...

# @app.get("/users/me")
# def users():
#     return {"message" : "its You...."}

# @app.get("/users/{user_id}")
# def user_id(user_id : int):
#     return {"user_id" : user_id}

# ------------------------------------------------

# Next Task 🎯
# You are creating a Book API.

# Write two routes in the correct order:

# A fixed route: /books/popular which returns {"message": "These are popular books"}
# A dynamic route: /books/{book_id} (where book_id is an int) which returns {"book_id": book_id}
# Give it a try and paste your code!

# @app.get("/books/popular")
# def books_p():
#     return {"message" : "There are popular books"}

# @app.get("/books/{book_id}")
# def book_id(book_id : int):
#     return {"book_id" : book_id}    

# ---------------------------------------------------

# Concept 3: Restricting Choices with Enum
# For example: A user can only pick a model of car: "sedan", "suv", or "truck". Anything else should be an error.

# class Cars_Modal(str,Enum):
#     sedan = "sedan"
#     suv = "suv"
#     truck = "truck"

# @app.get("/cars/{cars_name}")
# def cars(cars_name : Cars_Modal):
#     return {"car type" : cars_name}

# Next Task 🎯
# Create an API for food delivery with restricted choices:

# Create an Enum called FoodCategory with 3 choices:
# "pizza"
# "burger"
# "salad"
# Create an endpoint: /food/{category_name}
# Use FoodCategory as the type for category_name.
# Return: {"category": category_name}

# from fastapi import FastAPI
# from enum import Enum

# app = FastAPI()

# class food_items(str,Enum):
#     pizza = "pizza"
#     burger = "burger"
#     salad = "salad"

# @app.get("/food/{category_name}")
# def food(category_name : food_items):
#     return {"category" : category_name}

# ----------------------------------------------------------

# Concept 4: Path Parameter Validation (Path)
# from fastapi import FastAPI ,Path

# app = FastAPI()

# @app.get("/items/{item_id}")
# def user_id(item_id : int = Path(
#     title = "The ID of the item",
#     gt = 0,
#     le = 1000
# )):
#     return {"items id " : item_id}

# Validation Shortcuts to Remember:
# gt = Greater Than (>)
# ge = Greater than or Equal to (>=)
# lt = Less Than (<)
# le = Less than or Equal to (<=)

# Next Task 🎯
# Write an endpoint for checking a student's grade:

# Create a route: /students/{grade}
# grade should be an int.
# Use Path(...) to ensure the grade is:
# ge (greater than or equal to) 0
# le (less than or equal to) 100
# Return: {"grade": grade}

# from fastapi import FastAPI,Path

# app = FastAPI()

# @app.get("/students/{grade}")
# def std_g(grade : int = Path(
#     ge = 0,
#     le = 100
# )):
#     return {"grade" : grade}

# ------------------------------------------------------

# Concept 5: String Validations with Path

# from fastapi import FastAPI,Path

# app = FastAPI()

# @app.get("/user/{user_name}")
# def user(user_name : str = Path(
#     min_length = 3,
#     max_length = 10,
#     description = "Checking validation characters"
# )):
#     return {"user name " : user_name}

# Next Task 🎯
# Imagine you are building an inventory system where every item has a Product Code:

# Create a route: /products/{code}
# code must be a str.
# Use Path(...) to ensure:
# min_length is 4
# max_length is 8
# Return: {"product_code": code}

# from fastapi import FastAPI,Path

# app = FastAPI()

# @app.get("/products/{code}")
# def prod_cod(code : str = Path(
#     min_length = 4,
#     max_length = 8
# )):
#     return {"product_code ": code}

# ------------------------------------------------------------

# Concept 6: Path Parameters Containing Paths (:path)
# Normally, FastAPI treats slashes (/) as dividers between different parts of a route.

# For example, if your route is /files/{file_name}:

# Visiting /files/notes.txt works fine: file_name = "notes.txt".
# But what if you pass a folder path, like /files/documents/notes.txt?
# ❌ It will fail! FastAPI will say "Not Found" because it thinks documents and notes.txt are two separate paths.
# The Solution: :path
# If you tell FastAPI {file_path:path}, it tells FastAPI:

# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/files/{file_path:path}")
# def path(file_path : str):
#     return {"file Path ": file_path}

# Next Task 🎯
# Imagine you are building a system that tracks images stored in sub-folders:

# Create a route: /images/{image_path:path}
# Function parameter: image_path as a str.
# Return: {"image_path": image_path}

# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/images/{image_path:path}")
# def image(image_path : str):
#     return {"image_path" : image_path}

# ----------------------------------------------------------------

# Concept 7: Regex Patterns with Path (Pattern Matching)
# What if you have a specific code format, like a Product SKU or a Vehicle Registration Plate, and you want to ensure it matches an exact pattern?

# For example:

# A product code must be 2 letters followed by 3 numbers (e.g., AB123, XY999).
# You can use regular expressions with the pattern argument in Path:

# from fastapi import FastAPI,Path

# app = FastAPI()

# @app.get("/items/{item_id}")
# def check(item_id : str = Path(
#     pattern = r"^[a-z]{3}$"
# )):
#     return {"items id" : item_id}

# --------------------------------------------------------------

# "Boss Level" Challenge 🏆 🎯
# Let's combine several things you've learned into one route!

# Scenario: You are building an employee lookup endpoint.

# Write a route with these requirements:

# Endpoint: /departments/{dept_name}/employee/{emp_id}
# dept_name must be a string with:
# min_length=2
# max_length=15
# emp_id must be an integer that is:
# ge (greater than or equal to) 1
# le (less than or equal to) 9999
# Return:
# JSON

# {
#   "department": dept_name,
#   "employee_id": emp_id
# }

from fastapi import FastAPI,Path

app = FastAPI()

@app.get("/departments/{dept_name}")
def dname(dept_name : str):
    return {"Department" :dept_name}

@app.get("/employee/{emp_id}")
def emp_name(emp_id : int):
    return {"Employee" : emp_id}

@app.get("/departments/{dept_name}/employee/{emp_id}")
def fun(dept_name : str = Path(
    min_length = 2,
    max_length = 15
) , emp_id : int = Path(
    ge = 1,
    le = 9999
)):
    return {"department" : dept_name , "employee_id": emp_id}

# ------------------------------------------------------------------