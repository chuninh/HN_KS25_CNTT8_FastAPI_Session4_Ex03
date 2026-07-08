"""
1.Input của bài toán là API:GET /products
2.Output mong muốn:
    Nếu ko truyền tham số => trả về toàn bộ danh sách sản phẩm.
    Nếu truyền keyword => trả về các sản phẩm có tên chứa từ khóa (ko phân biệt hoa/thường)
    Nếu truyền max_price => trả về các sản phẩm có giá nhỏ hơn hoặc bằng giá trị này
    Nếu truyền cả hai => trả về các sản phẩm thỏa mãn cả hai điều kiện
    Nếu max_price < 0 => trả về:{"detail": "max_price ko được âm"}
3.Đề xuất giải pháp xử lý:
    Khai báo hai Query Parameters:
        keyword: str = None
        max_price: float = None
        Kiểm tra max_price
            Nếu nhỏ hơn 0 thì trả về lỗi
        Ban đầu lấy toàn bộ danh sách sản phẩm
        Nếu có keyword thì lọc theo tên
        Nếu có max_price thì tiếp tục lọc theo giá
        Trả về danh sách sau khi lọc
4.các bước xử lý:
    Khởi tạo ứng dụng FastAPI
    Tạo danh sách products
    Tạo API GET /products
    Nhận keyword và max_price từ Query Parameters
    Kiểm tra max_price có âm hay ko
    Lọc sản phẩm theo keyword nếu có
    Lọc tiếp theo max_price nếu có
    Trả về kết quả
"""

from fastapi import FastAPI, HTTPException

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]


@app.get("/products")
def get_products(keyword: str = None, max_price: float = None):
    if max_price is not None and max_price < 0:
        raise HTTPException(
            status_code=400,
            detail="max_price không được âm"
        )

    result = products

    if keyword is not None:
        result = [
            product
            for product in result
            if keyword.lower() in product["name"].lower()
        ]

    if max_price is not None:
        result = [
            product
            for product in result
            if product["price"] <= max_price
        ]

    return result