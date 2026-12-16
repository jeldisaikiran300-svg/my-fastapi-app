# What is Dependency Injection? (Simple Analogy)
# Imagine you own a restaurant.
# Every time a chef cooks a dish, they need chopped onions:

# Without Dependency Injection: Every chef has to stop, peel the onion, chop the onion, and wash the knife before cooking. (Lots of repeated code!)
# With Dependency Injection: A helper prepares the chopped onions beforehand and simply hands them to the chef whenever a dish requires them.
# In FastAPI, a Dependency is just a function that runs before your endpoint runs. It does work and passes the result into your endpoint!


# from fastapi import FastAPI,Depends

# app = FastAPI()

# def common_parameter(skip : int = 0 , limit : int = 10):
#     return {"skip" : skip , "limit" : limit}

# @app.get("/user")
# def read_users(users : dict = Depends(common_parameter)):
#     return {"message" : "Fetching users" , "user":users}

# @app.get("/items")
# def read_item(items : dict = Depends(common_parameter)):
#     return {"message" : "Fetching items" , "items" : items}

# First Depends Task 🎯
# Let's write a simple dependency that checks if an API Key is provided in the query parameters:

# Requirements:

# Import Depends, HTTPException, status from fastapi.
# Write a dependency function called verify_key(api_key: str | None = None):
# If api_key != "secret123": raise HTTPException with status 401 Unauthorized and detail "Invalid API Key".
# Otherwise, return api_key.
# Create a protected route: @app.get("/secure-data/")
# Use Depends(verify_key) in the function parameter:
# key: str = Depends(verify_key)
# Return: {"message": "Access granted!", "key": key}

# from fastapi import FastAPI, Depends,HTTPException,status

# app = FastAPI()

# def verify_key(api_key : str | None = None):
#     if api_key != "secret123":
#         raise HTTPException(
#             status_code = status.HTTP_401_UNAUTHORIZED,
#             detail = "Invalid API key"
#         )
#     return api_key


# @app.get("/secure-data/")
# def checks(user_data_key : str = Depends(verify_key)):
#     return {"message" : "Access granted!" , "key" : user_data_key}

