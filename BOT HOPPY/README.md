# 🤖 Bot Telegram - Link Registration

Bot Telegram với chức năng hiển thị các link để người dùng tham gia và đăng ký.

## ✨ Tính năng

- 8 nút Link 1-8 để người dùng tham gia
- Nút "CHỌN 1 TRONG LINK Ở TRÊN ĐỂ ĐĂNG KÝ" (chỉ hiển thị, không thể bấm)
- Nút "LIÊN HỆ ADMIN" để liên hệ hỗ trợ
- Nút "LINK ĐĂNG KÝ" để đăng ký

## 🚀 Cài đặt

### 1. Cài đặt dependencies
```bash
pip install -r requirements.txt
```

### 2. Tạo Bot Token
1. Mở Telegram và tìm @BotFather
2. Gửi lệnh `/newbot`
3. Đặt tên cho bot
4. Lưu lại Bot Token

### 3. Cấu hình
1. Tạo file `.env` từ `env_example.txt`
2. Thêm Bot Token vào file `.env`:
```
BOT_TOKEN=your_bot_token_here
```

3. Chỉnh sửa các link trong `config.py`:
```python
LINKS = {
    'link1': 'https://t.me/your_link1',
    'link2': 'https://t.me/your_link2',
    # ... thêm các link khác
}

ADMIN_CONTACT = "https://t.me/your_admin"
REGISTRATION_LINK = "https://t.me/your_registration"
```

### 4. Chạy bot
```bash
python bot.py
```

## 📱 Sử dụng

1. Gửi `/start` để bắt đầu
2. Bấm vào các Link 1-8 để tham gia
3. Bấm "LINK ĐĂNG KÝ" để đăng ký
4. Bấm "LIÊN HỆ ADMIN" nếu cần hỗ trợ

## 🛠️ Cấu trúc file

- `bot.py` - File chính chứa logic bot
- `config.py` - Cấu hình bot và các link
- `requirements.txt` - Dependencies
- `env_example.txt` - Mẫu file cấu hình

## 📝 Lưu ý

- Nút "CHỌN 1 TRONG LINK Ở TRÊN ĐỂ ĐĂNG KÝ" được thiết kế chỉ để hiển thị, không thể bấm
- Tất cả các link có thể được tùy chỉnh trong file `config.py`
- Bot sử dụng python-telegram-bot version 20.7
