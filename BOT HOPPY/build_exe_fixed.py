import PyInstaller.__main__
import os
import sys

def build_exe():
    """Build file EXE duy nhất từ bot_gui_standalone.py"""
    
    print("🔨 Bắt đầu build file EXE...")
    
    # Các tham số cho PyInstaller
    args = [
        'bot_gui_standalone.py',  # File chính
        '--onefile',              # Tạo 1 file EXE duy nhất
        '--windowed',             # Không hiển thị console
        '--name=TelegramBotManager',  # Tên file EXE
        '--icon=hoppy_icon.ico',  # Icon cho file EXE
        '--add-data=hoppy_icon.ico;.',  # Thêm icon vào EXE
        '--hidden-import=customtkinter',
        '--hidden-import=tkinter',
        '--hidden-import=requests',
        '--hidden-import=json',
        '--hidden-import=threading',
        '--hidden-import=time',
        '--hidden-import=datetime',
        '--hidden-import=winreg',
        '--hidden-import=os',
        '--hidden-import=sys',
        '--clean',                # Xóa cache cũ
        '--noconfirm',            # Không hỏi xác nhận
    ]
    
    try:
        # Chạy PyInstaller
        PyInstaller.__main__.run(args)
        
        print("✅ Build thành công!")
        print("📁 File EXE được tạo tại: dist/TelegramBotManager.exe")
        print("🎉 Bạn có thể chạy file EXE này trên bất kỳ máy Windows nào!")
        
    except Exception as e:
        print(f"❌ Lỗi khi build: {e}")
        return False
    
    return True

if __name__ == "__main__":
    # Kiểm tra xem có file bot_gui_standalone.py không
    if not os.path.exists('bot_gui_standalone.py'):
        print("❌ Không tìm thấy file bot_gui_standalone.py!")
        print("Vui lòng đảm bảo file này tồn tại trong thư mục hiện tại.")
        sys.exit(1)
    
    # Kiểm tra xem có file icon không
    if not os.path.exists('hoppy_icon.ico'):
        print("⚠️ Không tìm thấy file hoppy_icon.ico!")
        print("Sẽ build không có icon.")
        # Xóa tham số icon
        args = [
            'bot_gui_standalone.py',
            '--onefile',
            '--windowed',
            '--name=TelegramBotManager',
            '--hidden-import=customtkinter',
            '--hidden-import=tkinter',
            '--hidden-import=requests',
            '--hidden-import=json',
            '--hidden-import=threading',
            '--hidden-import=time',
            '--hidden-import=datetime',
            '--hidden-import=winreg',
            '--hidden-import=os',
            '--hidden-import=sys',
            '--clean',
            '--noconfirm',
        ]
    
    print("🚀 Bắt đầu quá trình build...")
    success = build_exe()
    
    if success:
        print("\n🎉 HOÀN THÀNH!")
        print("📋 Hướng dẫn sử dụng:")
        print("   1. File EXE được tạo tại: dist/TelegramBotManager.exe")
        print("   2. Copy file này đến máy khác và chạy")
        print("   3. Cấu hình sẽ được lưu trong Windows Registry")
        print("   4. Không cần file config bên ngoài")
        print("   5. Chỉ cần 1 file EXE duy nhất!")
    else:
        print("\n❌ BUILD THẤT BẠI!")
        print("Vui lòng kiểm tra lỗi và thử lại.")
