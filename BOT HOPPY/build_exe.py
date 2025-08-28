import PyInstaller.__main__
import os
import shutil

def build_exe():
    print("🔨 Bắt đầu build file .exe...")
    
    # Tạo thư mục build nếu chưa có
    if not os.path.exists("build"):
        os.makedirs("build")
    
    # Tạo thư mục dist nếu chưa có
    if not os.path.exists("dist"):
        os.makedirs("dist")
    
    # Cấu hình PyInstaller
    PyInstaller.__main__.run([
        'bot_gui_standalone.py',  # File chính standalone
        '--onefile',  # Đóng gói thành 1 file
        '--windowed',  # Không hiển thị console
        '--name=TelegramBotManager',  # Tên file .exe
        '--icon=' + os.path.abspath('hoppy_icon.ico'),  # Icon cho file .exe với đường dẫn tuyệt đối
        '--hidden-import=customtkinter',
        '--hidden-import=requests',
        '--hidden-import=json',
        '--hidden-import=threading',
        '--hidden-import=time',
        '--hidden-import=datetime',
        '--hidden-import=os',
        '--hidden-import=sys',
        '--clean',  # Dọn dẹp cache
        '--distpath=dist',  # Thư mục output
        '--workpath=build',  # Thư mục build
        '--noconfirm',  # Không hỏi xác nhận
    ])
    
    print("✅ Build hoàn thành!")
    print("📁 File .exe được tạo tại: dist/TelegramBotManager.exe")
    print("🎉 Bạn có thể copy file .exe này sang máy khác và chạy!")

if __name__ == "__main__":
    build_exe()
