"""
1. Đây là đường dẫn cố định /products/product_id, không phải /products/1
2. @app.get("/products/product_id")
3. Vì product_id không được đặt trong dấu ngoặc nhọn {}.
4. @app.get("/products/{product_id}")
"""

from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

@app.get("/products/{product_id}")
async def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return {
                "message": "Tìm thấy sản phẩm",
                "data": product
            }

    return {
        "message": "Không tìm thấy sản phẩm"
    }