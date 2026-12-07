# Concept 1: What is a Request Body?
# So far, we sent data through the URL (like /items/5 or ?skip=0).

# Think of URL parameters like writing on a postcard: everyone can see it, and you can only fit a tiny bit of text.

# A Request Body is like putting a letter inside an envelope:

# It can hold large amounts of structured data (like JSON).
# It is hidden from the URL bar (great for passwords, form submissions, and creating things).
# It is typically used with POST, PUT, or PATCH requests (rarely with GET).

# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# class items(BaseModel):
#     name : str
#     price : float
#     in_stock : bool = True


# @app.post("/items")
# def store(item : items):
#     return {
#         "message" : f"Item {item.name} we created!",
#         "price with tax": item * 1.1,
#         "in_stock" : item.in_stock
#         }

# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()


# # 1. Define the shape of your data
# class Item(BaseModel):
#     name: str
#     price: float
#     in_stock: bool = True  # Optional with a default value


# # 2. Use it in a POST endpoint
# @app.post("/items/")
# def create_item(item: Item):
#     # 'item' is now a real Python object!
#     # You can access its fields with dot notation: item.name, item.price
#     return {
#         "message": f"Item '{item.name}' was created!",
#         "price_with_tax": item.price * 1.1,
#         "in_stock": item.in_stock,
#     }

# First Request Body Task 🎯
# Let's build an endpoint to register a new User:

# Requirements:

# Import BaseModel from pydantic.
# Create a Pydantic model named User with 3 fields:
# username: string (str)
# email: string (str)
# age: integer (int)
# Create a POST route: @app.post("/users/")
# Accept user: User as a parameter.
# Return:
# JSON

# {
#   "message": "User created successfully!",
#   "user_data": user
# }

# from fastapi import FastAPI
# from pydantic import BaseModel


# app = FastAPI()

# class register(BaseModel):
#     user_name : str
#     email : str
#     age : int

# @app.post("/register")
# def regis(user : register):
#     return {
#         "message" : f"{user.user_name} is succesfuly Register",
#         "user data" : user
#     }

# -------------------------------------------------------------------------------
# 
# Concept 2: Field Validation with Field
# Remember how we used Path() and Query() to add rules like min_length or ge?

# Inside a Pydantic model, you do the exact same thing using Field()!   

# from fastapi import FastAPI
# from pydantic import BaseModel,Field

# app = FastAPI()

# class Item(BaseModel):
#     name : str = Field(min_length = 3,max_length = 50)
#     price : float = Field(gt = 0 , description = "Price must be positive")
#     tax : float | None = Field(default = None,ge = 0)

# @app.post("/item")
# def items(item : Item):
#     return {
#         "message": f"Item '{item.name}' was created!",
#         "price_with_tax": item.price * 1.1,
#         "in_stock": item.tax
#     }
 
# Next Task 🎯
# Create an endpoint to add a new Product to an inventory:

# Import BaseModel and Field from pydantic.
# Create a model named Product:
# title: str with min_length=3 and max_length=30
# price: float that must be greater than 0 (gt=0)
# discount: int with default 0, must be between 0 and 100 (ge=0, le=100)
# Create a POST route: @app.post("/products/")
# Accept product: Product
# Return:
# JSON

# {
#   "message": "Product added!",
#   "product": product
# } 

# from fastapi import FastAPI
# from pydantic import BaseModel,Field

# app = FastAPI()

# class product(BaseModel):
#     title : str = Field(min_length = 3 , max_length = 30)
#     price : float = Field(gt = 0)
#     discount : int | None = Field(default = 0 , ge = 0 , le = 100)

# @app.post("/product")
# def prod(product : product):
#     return {
#         "message" : "product add",
#         "Product" : product
#     }

# -----------------------------------------------------------------

# Concept 3: The "Trifecta" (Path + Query + Body Together!)
# FastAPI is smart enough to handle all three in a single route:

# Path Parameter: Declared in the URL path {...}.
# Body: Declared using a BaseModel.
# Query Parameter: Any simple type (str, int, bool) not in the URL path.
# FastAPI looks at your function arguments and automatically sorts them out!

# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# class item(BaseModel):
#     name : str 
#     price : float 

# @app.put("/items/{item_id}")
# def item(
#     item_id : int,
#     item : item,
#     notifiy_user : bool = True
#     ):
#     return {
#         "item_id" : item_id,
#         "items" : item,
#         "notifiy_user" : notifiy_user
#         }

# Next Task 🎯 (The Trifecta Challenge)
# Write an update endpoint for a blog post:

# Create a BaseModel called BlogPost:
# title: str
# content: str
# Create a PUT endpoint: /posts/{post_id}
# The function must accept:
# Path Parameter: post_id (int)
# Body: post (BlogPost)
# Query Parameter: published (bool, default True)
# Return:
# JSON

# {
#   "post_id": post_id,
#   "post": post,
#   "is_published": published
# }

# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# class BlogPost(BaseModel):
#     title : str 
#     content : str

# @app.put("/post/{post_id}")
# def Bp(
#     post_id : int ,
#     post : BlogPost,
#     published : bool = True
# ):
#     return {
#     "post_id": post_id,
#     "post": post,
#     "is_published": published
# }

# --------------------------------------------------------------------------------

# Concept 4: Nested Pydantic Models (Objects inside Objects)
# In the real world, JSON data is rarely flat. You often have objects inside objects or lists of objects.
# Example:

# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()
# class Address(BaseModel):
#     city : str
#     country : str

# class userprofile(BaseModel):
#     name : str
#     address : Address

# @app.put("/users")
# def user(profile : userprofile):
#     city_name = profile.address.city
#     return {f"message : {profile.name} live in {city_name}"}


# Next Task 🎯
# Let's build an endpoint to create a Company:

# Create a child model named Location:
# city: str
# postal_code: int
# Create a parent model named Company:
# name: str
# headquarters: Location (uses the Location model!)
# Create a POST route: @app.post("/companies/")
# Accept company: Company
# Return:
# JSON

# {
#   "company_name": company.name,
#   "city": company.headquarters.city
# }

# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# class Location(BaseModel):
#     city : str
#     postal_code : int

# class comp(BaseModel):
#     name : str
#     headquarters : Location

# @app.put("/company/")
# def comp(company : comp):
#     return {"company_name" : company.name, "city" : company.headquarters.city}

# ----------------------------------------------------------------------------------------------

# Concept 5: Protecting Sensitive Data with response_model
# Here is a huge real-world problem:
# When a user signs up, they send a password. You must NEVER return that password back in the response!

# FastAPI has a built-in superhero feature for this called response_model.

# You can define two models:

# One for the Input (includes password)
# One for the Output (excludes password)

# from fastapi import FastAPI
# from pydantic import BaseModel,EmailStr

# app = FastAPI()

# class UserIn(BaseModel):
#     user_name : str
#     password : str
#     email : EmailStr

# class UserOut(BaseModel):
#     user_name : str
#     email : EmailStr

# @app.post("/user" , response_model = UserOut)
# def user(user :UserIn):
#     return user

# Next Task 🎯
# Let's build a secure user creation endpoint using response_model:

# Create a model named UserCreate:
# username: str
# password: str
# email: str
# Create a model named UserResponse:
# username: str
# email: str
# (Notice: no password!)
# Create a POST route: @app.post("/users/", response_model=UserResponse)
# Function parameter: user: UserCreate
# Return: user

# from fastapi import FastAPI
# from pydantic import BaseModel,EmailStr

# app = FastAPI()

# class UserIn(BaseModel):
#     user_name : str
#     password : str
#     email : EmailStr

# class UserOut(BaseModel):
#     user_name : str
#     email : EmailStr

# @app.post("/user/", response_model = UserOut)
# def user(user : UserIn):
#     return user

