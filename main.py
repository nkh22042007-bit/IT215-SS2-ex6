# =====================================================================
# BÁO CÁO PHÂN TÍCH VÀ THIẾT KẾ BÀI TẬP: MINI API KHÓA HỌC
#
# 1. Các Endpoints triển khai:
#    - GET /health: Kiểm tra trạng thái hệ thống.
#    - GET /courses: Lấy toàn bộ danh sách khóa học có trong DB mẫu.
#    - GET /courses/{course_id}: Lấy thông tin chi tiết một khóa học theo id.
#
# 2. Phân tích các ràng buộc & bẫy lỗi của API chi tiết (API 3):
#    - Trường hợp 1 (Dữ liệu không hợp lệ): Nếu course_id <= 0 -> Trả về lỗi 400 Bad Request kèm thông báo lỗi phù hợp.
#    - Trường hợp 2 (Không tìm thấy): Nếu duyệt hết danh sách không có id trùng khớp -> Trả về lỗi 404 Not Found.
#    - Trường hợp 3 (Thành công): Tìm thấy id hợp lệ -> Trả về Object thông tin khóa học đó (HTTP 200).
# =====================================================================

from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

# Database mẫu (Đảm bảo có ít nhất 3 khóa học theo yêu cầu)
courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    },
    {
        "id": 3,
        "code": "RJS201",
        "name": "ReactJS Advanced",
        "level": "intermediate",
        "price": 3500000
    }
]

# --- API 1: Kiểm tra hệ thống ---
@app.get("/health")
def check_health():
    return {"message": "API is running"}


# --- API 2: Lấy danh sách khóa học ---
@app.get("/courses")
def get_all_courses():
    return courses


# --- API 3: Xem chi tiết khóa học (Có xử lý bẫy lỗi đầu vào) ---
@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    # Ràng buộc 1: Nếu course_id <= 0 -> Trả về lỗi phù hợp (400 Bad Request)
    if course_id <= 0:
        return JSONResponse(
            status_code=400,
            content={"message": "ID khóa học phải là số nguyên dương lớn hơn 0"}
        )
        
    # Duyệt danh sách tìm khóa học khớp với ID
    for course in courses:
        if course["id"] == course_id:
            # Tìm thấy khóa học, trả về thông tin (Mặc định status code là 200)
            return course
            
    # Ràng buộc 2: Duyệt hết mảng mà không tìm thấy -> Trả về lỗi 404 Not Found
    return JSONResponse(
        status_code=404,
        content={"message": f"Không tìm thấy khóa học nào có ID bằng {course_id}"}
    )