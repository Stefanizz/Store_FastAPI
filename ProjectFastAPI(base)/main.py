import mysql.connector
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="ZkSTeffiN_728",
        database="storeFastAPI_db"
    )

class Product(BaseModel):
    name: str
    price: float
    quantity: int


@app.post("/products")
def create_product(product: Product):
    name = product.name
    price = product.price
    quantity = product.quantity

    if not name.strip():
        raise HTTPException(status_code=400, detail="Product name is required")
    if price < 0:
        raise HTTPException(status_code=400, detail="Price must be positive")
    if quantity < 0:
        raise HTTPException(status_code=400, detail="Quantity must be positive")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO products (name, price, quantity) VALUES (%s, %s, %s)",
        (name, price, quantity))
    conn.commit()
    cursor.close()
    conn.close()
    return {"message": f"Product '{name}' added successfully!"}

@app.get('/products')
def get_product():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    cursor.close()
    conn.close()
    return {'products': products}

@app.get("/products/{id}")
def get_product(id: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products WHERE id = %s", (id,))
    products = cursor.fetchall()
    cursor.close()
    conn.close()
    if not products:
        raise HTTPException(status_code=404, detail="Product not found")
    return {'product': products}


@app.put("/products/{id}")
def update_product(id: int, updated: Product):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products WHERE id=%s", (id,))
    if cursor.fetchone() is None:
        cursor.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Product not found")

    sql = "UPDATE products SET name=%s, price=%s, quantity=%s WHERE id=%s"
    cursor.execute(sql, (updated.name, updated.price, updated.quantity, id))
    conn.commit()
    cursor.close()
    conn.close()

    return {"message": "Product updated!"}


@app.delete("/products/{id}")
def delete_product(id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products WHERE id=%s", (id,))
    if cursor.fetchone() is None:
        cursor.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Product not found")
    sql = "DELETE FROM products WHERE id = %s"
    cursor.execute(sql, (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return {'message': f'Product with id {id} successfully deleted!'}


