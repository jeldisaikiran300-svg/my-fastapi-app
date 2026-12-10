# The Sample Database (Imagine an Amazon Store):
products_db = [
    {"id": 1, "name": "iPhone 15", "price": 999, "in_stock": True},
    {"id": 2, "name": "Samsung Galaxy", "price": 800, "in_stock": False},
    {"id": 3, "name": "Phone Case", "price": 20, "in_stock": True},
    {"id": 4, "name": "MacBook Pro", "price": 1500, "in_stock": True},
]

# 1. Exact Match Filter (e.g., "Show only items in stock")
# for item in products_db :
#     if item["in_stock"] == True:
#         print(item)

# another way 
filter_in_stock = [item["name"] for item in products_db if item["in_stock"] == True]
print(filter_in_stock)