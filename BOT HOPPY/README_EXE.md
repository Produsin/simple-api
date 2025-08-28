# 🤖 Telegram Bot Manager - File EXE

## 📋 Mô tả
Ứng dụng GUI để quản lý Telegram Bot với giao diện đẹp và dễ sử dụng. **Chỉ cần 1 file EXE duy nhất**, không cần file config bên ngoài.

## ✨ Tính năng chính

### 🔧 Cấu hình thông minh
- ✅ **Lưu cấu hình trong Windows Registry** - Không tạo file config bên ngoài
- ✅ **Tự động load cấu hình** khi khởi động lại ứng dụng
- ✅ **Popup thông báo** khi lưu cấu hình thành công
- ✅ **Chỉ 1 file EXE duy nhất** - Không cần file khác

### 🎨 Giao diện đẹp
- ✅ **Dark theme** hiện đại
- ✅ **Tab interface** dễ sử dụng
- ✅ **Responsive design** - Tự động điều chỉnh kích thước
- ✅ **Icon đẹp** cho từng chức năng

### 🤖 Bot Management
- ✅ **Khởi động/Dừng bot** với 1 click
- ✅ **Real-time logs** - Xem hoạt động bot theo thời gian thực
- ✅ **Status indicator** - Hiển thị trạng thái bot
- ✅ **Error handling** - Xử lý lỗi thông minh

## 🚀 Cách sử dụng

### 1. Chạy ứng dụng
```
Double-click vào file: TelegramBotManager.exe
```

### 2. Cấu hình Bot Token
- Nhập Bot Token từ @BotFather vào ô "Bot Token"
- Token có dạng: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`

### 3. Tùy chỉnh tin nhắn chào mừng
- Vào tab "💬 Message"
- Chỉnh sửa tin nhắn chào mừng
- Nhấn "💾 LƯU TẤT CẢ CẤU HÌNH"

### 4. Cấu hình các link
- Vào tab "🔗 Links 1-8"
- Nhập URL cho từng link (8 link)
- Nhấn "💾 LƯU TẤT CẢ CẤU HÌNH"

### 5. Cấu hình Admin & Đăng ký
- Vào tab "👤 Admin & Đăng Ký"
- Nhập link liên hệ admin
- Nhập link đăng ký
- Nhấn "💾 LƯU TẤT CẢ CẤU HÌNH"

### 6. Khởi động Bot
- Nhấn nút "🚀 KHỞI ĐỘNG BOT"
- Bot sẽ bắt đầu hoạt động
- Xem logs trong tab "📋 Logs"

## 📁 Cấu trúc thư mục

```
📦 TelegramBotManager/
├── 📄 TelegramBotManager.exe    # File EXE chính (DUY NHẤT)
└── 🗂️ Windows Registry          # Cấu hình được lưu tự động
```

## 🔧 Cấu hình được lưu

### Windows Registry Location
```
HKEY_CURRENT_USER\Software\TelegramBotManager\
```

### Các giá trị được lưu
- `WELCOME_MESSAGE` - Tin nhắn chào mừng
- `ADMIN_CONTACT` - Link liên hệ admin
- `REGISTRATION_LINK` - Link đăng ký
- `LINK_1` đến `LINK_8` - 8 link chính

## 🎯 Lợi ích

### 💾 Không cần file config
- Cấu hình được lưu trong Windows Registry
- Không tạo file bên ngoài
- Bảo mật tốt hơn

### 🔄 Tự động load
- Khi khởi động lại app, cấu hình tự động được load
- Không cần nhập lại thông tin

### 📱 Portable
- Chỉ cần 1 file EXE
- Copy đến máy khác và chạy ngay
- Không cần cài đặt

### 🎨 UX tốt
- Popup thông báo khi lưu thành công
- Giao diện đẹp, dễ sử dụng
- Logs real-time

## 🚨 Lưu ý quan trọng

### ✅ Đã sửa
- ❌ **Bỏ nút "TEST NÚT"** - Không còn nút test
- ✅ **Nút "LƯU TẤT CẢ CẤU HÌNH" hoạt động** - Lưu được cấu hình
- ✅ **Popup thông báo** - Hiển thị khi lưu thành công
- ✅ **Chỉ 1 file EXE** - Không tạo file khác

### 🔒 Bảo mật
- Bot Token được lưu trong Windows Registry
- Không lưu ra file text
- Chỉ người dùng hiện tại có thể truy cập

### 🆘 Hỗ trợ
- Nếu gặp lỗi, kiểm tra logs trong tab "📋 Logs"
- Đảm bảo Bot Token hợp lệ
- Kiểm tra kết nối internet

## 📞 Liên hệ
Nếu cần hỗ trợ, vui lòng liên hệ qua Telegram hoặc email.

---

**🎉 Chúc bạn sử dụng Telegram Bot Manager hiệu quả!**
