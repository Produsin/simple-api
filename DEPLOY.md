# 🚀 Hướng dẫn Deploy lên Render.com

## Bước 1: Tạo tài khoản GitHub
1. Truy cập: https://github.com
2. Đăng ký tài khoản miễn phí
3. Tạo repository mới tên `simple-api`

## Bước 2: Upload code lên GitHub
```bash
# Khởi tạo Git repository
git init
git add .
git commit -m "Initial commit"

# Kết nối với GitHub (thay YOUR_USERNAME bằng username GitHub của bạn)
git remote add origin https://github.com/YOUR_USERNAME/simple-api.git
git branch -M main
git push -u origin main
```

## Bước 3: Tạo tài khoản Render
1. Truy cập: https://render.com
2. Nhấn "Get Started for Free"
3. Đăng ký bằng GitHub account

## Bước 4: Deploy API
1. Trong Render Dashboard, nhấn "New +"
2. Chọn "Web Service"
3. Kết nối với GitHub repository `simple-api`
4. Cấu hình:
   - **Name**: `simple-api`
   - **Environment**: `Node`
   - **Build Command**: `npm install`
   - **Start Command**: `npm start`
   - **Plan**: `Free`

## Bước 5: Deploy
1. Nhấn "Create Web Service"
2. Đợi 2-3 phút để build và deploy
3. Lấy URL: `https://your-api-name.onrender.com`

## Bước 6: Test API
- Trang chủ: `https://your-api-name.onrender.com/`
- Danh sách users: `https://your-api-name.onrender.com/api/users`

## ⚠️ Lưu ý quan trọng:
- Render sẽ sleep sau 15 phút không có request
- Request đầu tiên sẽ mất 30-60 giây để wake up
- Sau đó API sẽ chạy bình thường

## 🔧 Monitoring
- Vào Render Dashboard để xem logs
- Kiểm tra uptime và performance
- Theo dõi usage để không vượt quá giới hạn miễn phí
