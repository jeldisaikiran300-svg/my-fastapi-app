# Concept 1: What is a Query Parameter?
# A Query Parameter is a set of key-value pairs that go at the end of a URL after a question mark (?).

# You see them everywhere on the web:

# Google search: https://google.com/search?q=fastapi
# YouTube: https://youtube.com/watch?v=12345
# Shopping: https://store.com/products?category=shoes&sort=price
# How FastAPI knows it is a Query Parameter:
# In FastAPI, any function argument that is NOT in the path automatically becomes a Query Parameter!

# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/items")
# def fu(skip : int = 0 , limit : int = 10):
#     return {"skip" : skip , "limit" : limit}

# First Query Parameter Task 🎯
# Write an endpoint that filters cars:

# Route: @app.get("/cars/")
# Function parameter 1: brand (type str, default value "Toyota")
# Function parameter 2: doors (type int, default value 4)
# Return:
# JSON

# {
#   "brand": brand,
#   "doors": doors
# }

# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/cars")
# def cars(brand : str = "Toyota", doors : int = 4):
#     return {"brand" : brand , "doors" : doors}

# ---------------------------------------------------------------------------

# Concept 2: Optional vs Required Query Parameters
# So far, both parameters had default values ("Toyota" and 4). But what if you want a parameter to be Required or completely Optional?

# 1. Required Query Parameter (No default value)
# If you don't give a parameter a default value, FastAPI forces the user to provide it:

# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/search")
# def QP(query : str ):
#     return {"query" : query}

# /search ❌ Error! (FastAPI says: "query" is missing)
# /search?query=fastapi ✅ Works!

# Optional Query Parameter (Defaults to None)
# If you want a parameter to be truly optional (user doesn't have to provide it, and there is no default value like "Toyota"):

# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/search")
# def QP(query : str | None = None):
#     return {"query" : query}

# Next Task 🎯
# Create a flight search route:

# Route: @app.get("/flights")
# Parameter 1: destination (type str) ➡️ Required (no default value)
# Parameter 2: airline (type str | None = None) ➡️ Optional
# Return:
# JSON

# {
#   "destination": destination,
#   "airline": airline
# }

# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/flights")
# def fly(destination : str ,airline : str | None = None):
#     return {"destination": destination, "airline": airline}

# ------------------------------------------------------------------------------

# Concept 3: Combining Path Parameters AND Query Parameters
# This is where the magic happens! You can use both in the exact same function.

# FastAPI knows which is which automatically:

# If the variable name is in {...} in the path ➡️ Path Parameter
# If the variable name is NOT in the path ➡️ Query Parameter

# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/items/{items_id}")
# def combining(items_id : int , q : str | None = None):
#     return {"items id" : items_id , "query" : q}

# Next Task 🎯
# Let's combine them! Build a User Profile endpoint:

# Route: @app.get("/users/{user_id}")
# Path Parameter: user_id (type int)
# Query Parameter: show_details (type bool, default value False)
# Return:
# JSON

# {
#   "user_id": user_id,
#   "show_details": show_details
# }
# Hint: FastAPI automatically converts strings like "true", "1", "yes", or "True" into the Python boolean True!

# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/user/{user_id}")
# def profile(user_id : int ,show_details : str | bool = False ):   #one small mistake i do?
#     return {"user_id" : user_id, "show_details" : show_details}


# Just one small point to explain about this line:

# Python

# show_details: str | bool = False  # 👈 You don't need 'str' here!
# You might think: "URLs are text, so isn't it a string?"

# The beauty of FastAPI is that it automatically converts the text into a real boolean for you!
# If you just write bool = False:

# /user/5?show_details=true ➡️ show_details becomes True
# /user/5?show_details=yes ➡️ show_details becomes True
# /user/5?show_details=1 ➡️ show_details becomes True
# /user/5?show_details=false ➡️ show_details becomes False
# So the cleanest way is simply:

# Python

# def profile(user_id: int, show_details: bool = False):

# from fastapi import FastAPI

# app = FastAPI()

# @app.get("user/{user_id}")
# def com(user_id : int , show_details : bool = False):
#     return {"user_id" : user_id , "show_details" : show_details}

# ------------------------------------------------------------------------

# Concept 4: Query Parameter Validation (Query)
# Remember how we used Path() to set limits like min_length and ge?
# FastAPI has an exact equivalent for query parameters called Query()!

# from fastapi import FastAPI,Query

# app = FastAPI()

# @app.get("/items")
# def fun(search : str | None = Query(
#     default = None,
#     min_length = 3,
#     max_length = 20,
#     description = "search keyword"
# )):
#     return {"search" : search }

# Next Task 🎯
# Create an endpoint to filter books by price:

# Route: @app.get("/books/")
# Query Parameter: max_price
# Type: float
# Default value: 50.0
# Validation using Query(...): must be greater than 0 (gt=0)
# Return:
# JSON

# {
#   "max_price": max_price
# }

# from fastapi import FastAPI,Query

# app = FastAPI()

# @app.get("/books/")
# def price(max_price : float | None = Query(
#     default = 50.0,
#     gt = 0
# )):
#     return {"books_price" : max_price}

# Quick tip on types:
# Because the default is 50.0 (a real number), this parameter is never going to be None. So you don't even need | None, you can just write:

# Python

# max_price: float = Query(default=50.0, gt=0)
# (You only need | None if the default is actually None).

# Concept 5: Query Parameter Lists (Multiple Values)
# What if you want a user to provide multiple values for the same query parameter?

# For example: Filtering items by multiple tags:
# http://127.0.0.1:8000/items/?tag=python&tag=fastapi&tag=web

# FastAPI handles this naturally using Python's list:

# from fastapi import FastAPI,Query

# app = FastAPI()

# @app.get("/items")
# def fun(tags : list[str] = Query(
#     # default = None
#     default = []
# )):
#     return {"tags":tags}

#  Next Task 🎯
# Create a movie filtering endpoint:

# Route: @app.get("/movies/")
# Query Parameter: genres
# Type: list[str]
# Default: ["action", "comedy"] (using Query(default=[...]))
# Return:
# JSON

# {
#   "selected_genres": genres
# }

# from fastapi import FastAPI,Query

# app = FastAPI()

# @app.get("/movies/")
# def movies(genres : list[str] = Query(
#     default = ["action" , "comeday"]
# )):
#     return {"selected_genres" : genres}

# ------------------------------------------------------------------

# Concept 6: Query Parameter Aliases (alias)
# Here is a common real-world problem:

# URLs often use hyphens/dashes, like this:
# http://127.0.0.1:8000/items/?item-query=laptop

# The Problem:
# In Python, variable names cannot have hyphens!

# from fastapi import FastAPI,Query

# app = FastAPI()

# @app.get("/items")
# def item(item_query : str = Query(
#     default = None,
#     alias = "item-query"
# )):
#     return {"sub-items" : item_query}

# Next Task 🎯
# Write a search route that uses a hyphenated query parameter:

# Route: @app.get("/search/")
# Python variable name: sort_by (type str, default "price")
# Use Query(..., alias="sort-by") so users in the URL use ?sort-by=...
# Return:
# JSON

# {
#   "sorted": sort_by
# }

# from fastapi import FastAPI,Query

# app = FastAPI()

# @app.get("/search/")
# def sea_fu(sort_by : str | None = Query(
#     default = "Price",
#     alias = "sort-by"
# )):
#     return {"sorted" : sort_by}

# ---------------------------------------------------------------------------

# Grand Finale Challenge 🏆 (Path + Query Combined)
# Let's test everything you've learned about both Path Parameters and Query Parameters in one realistic scenario!

# Scenario: You are building an API for an online store to browse products in a specific category.

# Requirements:

# Endpoint: /store/{category_id}
# Path Parameter:
# Variable: category_id (type int)
# Must be greater than or equal to 1 (ge=1)
# Query Parameter 1:
# Variable: min_price (type float, default 0.0)
# Must be greater than or equal to 0.0 (ge=0.0)
# Query Parameter 2 (Alias):
# Python Variable: sort_order (type str, default "asc")
# Must use the URL alias: "sort-order"
# Query Parameter 3 (Optional):
# Variable: tags (type list[str], default empty list [])
# Return:
# JSON

# {
#   "category": category_id,
#   "min_price": min_price,
#   "sort_order": sort_order,
#   "tags": tags
# }

# from fastapi import FastAPI,Path,Query

# app = FastAPI()

# @app.get("/store/{category_id}")
# def store_fuc(category_id : int = Path(
#     ge = 1
# ),min_price : float = Query(
#     default = 0.0,
#     ge = 0.0
# ),sort_order : str = Query(
#     alias = "sort-order",
#     default = "asc"
# ),tags : list[str] = Query(
#     default = []
# )):
#     return {"category" : category_id , "min_price" :min_price , "sort-order" : sort_order , "tags" : tags}

