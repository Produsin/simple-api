# 🤖 Bot Hoppy - Deploy lên Render.com

## 🚀 Hướng dẫn Deploy

### Bước 1: Chuẩn bị
1. **Có Bot Token** từ @BotFather
2. **Cập nhật config.py** với links thật
3. **Upload code** lên GitHub

### Bước 2: Deploy lên Render
1. **Truy cập**: https://render.com
2. **Tạo Worker Service** (không phải Web Service)
3. **Kết nối GitHub repository**
4. **Cấu hình**:
   - **Name**: `hoppy-bot`
   - **Environment**: `Python`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python bot.py`

### Bước 3: Cấu hình Environment Variables
Trong Render Dashboard, thêm:
- **BOT_TOKEN**: Token bot từ @BotFather

### Bước 4: Deploy
Nhấn "Create Worker Service" và đợi deploy xong.

## 📋 Tính năng Bot
- ✅ 8 nút Link (Link 1-8)
- ✅ Nút "LIÊN HỆ ADMIN"
- ✅ Nút "LINK ĐĂNG KÝ"
- ✅ Commands: /start, /help
- ✅ Inline Keyboard

## 🔧 Cấu hình
- **File chính**: `bot.py`
- **Config**: `config.py`
- **Dependencies**: `requirements.txt`

## ⚠️ Lưu ý
- Bot sẽ chạy 24/7 trên Render
- Không cần bật máy tính
- Tự động restart khi có lỗi
