@echo off
chcp 65001 >nul
echo.
echo ========================================
echo    🤖 TELEGRAM BOT MANAGER BUILDER
echo ========================================
echo.

echo 🔍 Kiểm tra môi trường...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Không tìm thấy Python!
    echo Vui lòng cài đặt Python trước.
    pause
    exit /b 1
)

echo ✅ Python đã được cài đặt

echo.
echo 📦 Kiểm tra dependencies...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo ⚠️ PyInstaller chưa được cài đặt
    echo Đang cài đặt PyInstaller...
    pip install pyinstaller
)

pip show customtkinter >nul 2>&1
if errorlevel 1 (
    echo ⚠️ CustomTkinter chưa được cài đặt
    echo Đang cài đặt CustomTkinter...
    pip install customtkinter
)

pip show requests >nul 2>&1
if errorlevel 1 (
    echo ⚠️ Requests chưa được cài đặt
    echo Đang cài đặt Requests...
    pip install requests
)

echo ✅ Tất cả dependencies đã sẵn sàng

echo.
echo 🔨 Bắt đầu build file EXE...
python build_exe_fixed.py

echo.
echo ========================================
echo           BUILD HOÀN THÀNH!
echo ========================================
echo.
echo 📁 File EXE được tạo tại: dist\TelegramBotManager.exe
echo.
echo 🎉 Tính năng của file EXE:
echo    ✅ Chỉ 1 file duy nhất, không cần file khác
echo    ✅ Lưu cấu hình trong Windows Registry
echo    ✅ Popup thông báo khi lưu thành công
echo    ✅ Không có nút TEST
echo    ✅ Tự động load cấu hình khi khởi động
echo.
echo 💡 Hướng dẫn sử dụng:
echo    1. Copy file EXE đến máy khác
echo    2. Chạy file EXE
echo    3. Cấu hình bot và lưu
echo    4. Khởi động bot
echo.
pause
