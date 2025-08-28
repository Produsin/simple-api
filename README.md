# Simple REST API

Một API RESTful đơn giản được xây dựng bằng Node.js và Express.js để quản lý danh sách users.

## 🚀 Cài đặt và Chạy

### Yêu cầu hệ thống
- Node.js (phiên bản 14 trở lên)
- npm (Node Package Manager)

### Bước 1: Cài đặt dependencies
```bash
npm install
```

### Bước 2: Chạy server
```bash
# Chạy trong production mode
npm start

# Hoặc chạy trong development mode (với nodemon)
npm run dev
```

Server sẽ chạy tại: `http://localhost:3000`

## 🌐 Deploy lên Render.com (24/7)

Để API chạy 24/7 mà không cần bật máy tính, hãy deploy lên Render.com:

### Hướng dẫn nhanh:
1. **Tạo GitHub repository** và upload code
2. **Đăng ký Render.com** (miễn phí)
3. **Deploy** theo hướng dẫn trong file `DEPLOY.md`

### URL sau khi deploy:
```
https://your-api-name.onrender.com
```

### Ưu điểm Render.com:
✅ Hoàn toàn miễn phí  
✅ Uptime 99.9%  
✅ SSL/HTTPS tự động  
✅ Tự động restart khi có lỗi  
✅ Monitoring và logs  
✅ Custom domain (tùy chọn)

## 📖 API Endpoints

### 1. Trang chủ
- **URL**: `GET /`
- **Mô tả**: Hiển thị thông tin API và danh sách endpoints

### 2. Lấy danh sách users
- **URL**: `GET /api/users`
- **Mô tả**: Lấy tất cả users
- **Response**:
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "name": "Nguyễn Văn A",
      "email": "nguyenvana@example.com",
      "age": 25
    }
  ],
  "count": 1
}
```

### 3. Lấy user theo ID
- **URL**: `GET /api/users/:id`
- **Mô tả**: Lấy thông tin user theo ID
- **Response**:
```json
{
  "success": true,
  "data": {
    "id": 1,
    "name": "Nguyễn Văn A",
    "email": "nguyenvana@example.com",
    "age": 25
  }
}
```

### 4. Tạo user mới
- **URL**: `POST /api/users`
- **Mô tả**: Tạo user mới
- **Body**:
```json
{
  "name": "Tên người dùng",
  "email": "email@example.com",
  "age": 25
}
```
- **Response**:
```json
{
  "success": true,
  "message": "Tạo user thành công",
  "data": {
    "id": 4,
    "name": "Tên người dùng",
    "email": "email@example.com",
    "age": 25
  }
}
```

### 5. Cập nhật user
- **URL**: `PUT /api/users/:id`
- **Mô tả**: Cập nhật thông tin user
- **Body**:
```json
{
  "name": "Tên mới",
  "email": "emailmoi@example.com",
  "age": 26
}
```

### 6. Xóa user
- **URL**: `DELETE /api/users/:id`
- **Mô tả**: Xóa user theo ID

## 🧪 Test API

### Sử dụng cURL

1. **Lấy danh sách users**:
```bash
curl http://localhost:3000/api/users
```

2. **Tạo user mới**:
```bash
curl -X POST http://localhost:3000/api/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Test User", "email": "test@example.com", "age": 25}'
```

3. **Lấy user theo ID**:
```bash
curl http://localhost:3000/api/users/1
```

4. **Cập nhật user**:
```bash
curl -X PUT http://localhost:3000/api/users/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "Updated Name", "age": 26}'
```

5. **Xóa user**:
```bash
curl -X DELETE http://localhost:3000/api/users/1
```

### Sử dụng Postman

1. Tải và cài đặt [Postman](https://www.postman.com/)
2. Import các requests sau:

**GET Users**:
- Method: GET
- URL: `http://localhost:3000/api/users`

**POST User**:
- Method: POST
- URL: `http://localhost:3000/api/users`
- Headers: `Content-Type: application/json`
- Body (raw JSON):
```json
{
  "name": "Test User",
  "email": "test@example.com",
  "age": 25
}
```

## 📁 Cấu trúc dự án

```
simple-api/
├── package.json          # Dependencies và scripts
├── server.js            # File chính của server
└── README.md            # Tài liệu hướng dẫn
```

## 🔧 Cấu hình

- **Port**: Mặc định là 3000, có thể thay đổi bằng biến môi trường `PORT`
- **Database**: Hiện tại sử dụng in-memory array, có thể thay thế bằng database thật

## 🚀 Bước tiếp theo

Để phát triển API này thành một ứng dụng hoàn chỉnh, bạn có thể:

1. **Thêm Database**: Sử dụng MongoDB, MySQL, hoặc PostgreSQL
2. **Authentication**: Thêm JWT hoặc session-based authentication
3. **Validation**: Sử dụng thư viện như Joi hoặc express-validator
4. **Testing**: Thêm unit tests với Jest
5. **Documentation**: Tích hợp Swagger/OpenAPI
6. **Deployment**: Deploy lên Heroku, AWS, hoặc Vercel

## 📞 Hỗ trợ

Nếu có thắc mắc, vui lòng tạo issue hoặc liên hệ với tôi!
