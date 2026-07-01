from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def search_products(keyword = None, max_price = None):
    if max_price is not None and float(max_price) < 0:
        return {
            "detail": "max_price không được âm"
        }
        
    result = []
    
    if keyword and max_price:
        for product in products:
            if keyword.lower() in product["name"].lower() and product["price"] <= float(max_price):
                result.append(product)
        return result

    elif keyword:
        for product in products:
            if keyword.lower() in product["name"].lower():
                result.append(product)
        return result

    elif max_price:
        for product in products:
            if product["price"] <= float(max_price):
                result.append(product)
        return result

    return products