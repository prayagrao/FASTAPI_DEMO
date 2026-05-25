from Products import Products
from fastapi import FastAPI
app = FastAPI()


@app.get("/")
def hello():
    return {"message": "hello"}


list_products = [Products(1, "apple", 100), Products(2, "sam", 200)]


@app.get("/products")
def products_list():
    result = []
    for prod in list_products:
        result.append(prod)
    return result


@app.get("/product/{id}")
def productbyid(id: int):
    for prod in list_products:
        if (prod.id == id):
            return {"res": prod}
