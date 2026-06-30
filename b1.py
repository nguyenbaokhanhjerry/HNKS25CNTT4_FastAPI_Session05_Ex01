# Phần 1: test case
# Test case 1
# Dữ liệu gửi lên
# {
#     "code": "SP001",
#     "name": "Laptop HP",
#     "price": 18000000,
#     "stock": 5
# }
# Kết quả hiện tại
# -> API vẫn tạo thành công sản phẩm mới
# Kết quả đúng mong muốn
# -> API phải báo lỗi:
#    "Mã sản phẩm đã tồn tại"
# Lỗi phát hiện
# -> API không kiểm tra trùng mã sản phẩm trước khi thêm vào danh sách
# Test case 2
# Dữ liệu gửi lên
# {
#     "code": "SP003",
#     "name": "Bàn phím cơ",
#     "price": 1200000,
#     "stock": 20
# }
# Kết quả hiện tại
# -> API tạo thành công sản phẩm mới
# Kết quả đúng mong muốn
# -> API tạo thành công sản phẩm mới với HTTP Status Code 201 Created
# Lỗi phát hiện
# -> API trả về Status Code 200 mặc định, chưa đúng yêu cầu nghiệp vụ
# Phần 2: code
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
app = FastAPI()
products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]
class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int
@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    for item in products:
        if item["code"] == product.code:
            raise HTTPException(
                status_code=400,
                detail="Mã sản phẩm đã tồn tại"
            )
    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }
    products.append(new_product)
    return {
        "message": "Create product successfully",
        "data": new_product
    }