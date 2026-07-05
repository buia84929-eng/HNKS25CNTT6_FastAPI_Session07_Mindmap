# Khi không tìm thấy đơn hàng, API chỉ dùng print() để thông báo nên luồng 
# xử lý vẫn tiếp tục. Theo chuẩn RESTful, cần dừng xử lý và trả về 404 Not Found

# API trả về lỗi bằng return thay vì raise HTTPException, đồng thời sử dụng trực tiếp các giá trị 
# trạng thái trong code (Magic Value), làm giảm tính bảo trì và dễ phát sinh lỗi khi cần thay đổi

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

VALID_STATUS = ["PENDING", "SHIPPING", "DELIVERED"]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    return next((o for o in orders_db if o["id"] == order_id), None)

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    if data.status not in VALID_STATUS:
        raise HTTPException(
            status_code=400,
            detail="Trạng thái không hợp lệ"
        )

    order["status"] = data.status

    return {
        "statusCode": 200,
        "message": "Cập nhật thành công",
        "data": order
    }