from fastapi import FastAPI, HTTPException

app = FastAPI()

orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,
        "supplier_id": "SUP_DELL_01"
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,
        "supplier_id": "SUP_LOGI_02"
    }
]

@app.get("/orders/{order_id}")
def get_order_detail(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return {
                "id": order["id"],
                "customer_name": order["customer_name"],
                "total_amount": order["total_amount"]
            }

    raise HTTPException(
        status_code=404,
        detail="Order not found"
    )

# API trả về 200 OK khi không tìm thấy đơn hàng, trong khi theo chuẩn RESTful 
# phải trả về 404 Not Found để thông báo tài nguyên không tồn tại

# API trả về cả hai trường nhạy cảm là profit_margin và supplier_id, làm lộ thông tin nội bộ. 
# Chỉ nên trả về các thông tin cần thiết cho người dùng như id, customer_name và total_amount