import customtkinter as ctk
import winreg
from tkinter import messagebox

# Cấu hình theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class SimpleTestGUI:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("🧪 Test Config GUI")
        self.root.geometry("600x400")
        
        # Khởi tạo registry
        self.registry_key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\TelegramBotManager")
        
        # Tạo giao diện
        self.create_widgets()
        
        # Load cấu hình hiện tại
        self.load_config()
        
    def create_widgets(self):
        # Frame chính
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Title
        title = ctk.CTkLabel(main_frame, text="🧪 TEST CẤU HÌNH", font=ctk.CTkFont(size=20, weight="bold"))
        title.pack(pady=10)
        
        # Welcome message
        msg_label = ctk.CTkLabel(main_frame, text="Tin nhắn chào mừng:")
        msg_label.pack(anchor="w", padx=20, pady=(10, 5))
        
        self.message_entry = ctk.CTkTextbox(main_frame, height=80, width=500)
        self.message_entry.pack(padx=20, pady=(0, 10))
        
        # Admin contact
        admin_label = ctk.CTkLabel(main_frame, text="Admin Contact:")
        admin_label.pack(anchor="w", padx=20, pady=(10, 5))
        
        self.admin_entry = ctk.CTkEntry(main_frame, width=500)
        self.admin_entry.pack(padx=20, pady=(0, 10))
        
        # Registration link
        reg_label = ctk.CTkLabel(main_frame, text="Registration Link:")
        reg_label.pack(anchor="w", padx=20, pady=(10, 5))
        
        self.reg_entry = ctk.CTkEntry(main_frame, width=500)
        self.reg_entry.pack(padx=20, pady=(0, 10))
        
        # Test link
        link_label = ctk.CTkLabel(main_frame, text="Test Link:")
        link_label.pack(anchor="w", padx=20, pady=(10, 5))
        
        self.link_entry = ctk.CTkEntry(main_frame, width=500)
        self.link_entry.pack(padx=20, pady=(0, 10))
        
        # Buttons
        button_frame = ctk.CTkFrame(main_frame)
        button_frame.pack(fill="x", padx=20, pady=20)
        
        save_button = ctk.CTkButton(
            button_frame, 
            text="💾 LƯU CẤU HÌNH", 
            command=self.save_config,
            fg_color="green",
            hover_color="darkgreen"
        )
        save_button.pack(side="left", padx=10)
        
        load_button = ctk.CTkButton(
            button_frame, 
            text="📖 LOAD CẤU HÌNH", 
            command=self.load_config,
            fg_color="blue",
            hover_color="darkblue"
        )
        load_button.pack(side="left", padx=10)
        
        clear_button = ctk.CTkButton(
            button_frame, 
            text="🗑️ XÓA TẤT CẢ", 
            command=self.clear_all,
            fg_color="red",
            hover_color="darkred"
        )
        clear_button.pack(side="left", padx=10)
        
        # Status label
        self.status_label = ctk.CTkLabel(main_frame, text="Sẵn sàng test...", font=ctk.CTkFont(size=12))
        self.status_label.pack(pady=10)
        
    def save_config(self):
        """Lưu cấu hình"""
        try:
            # Lấy dữ liệu từ UI
            welcome_msg = self.message_entry.get("1.0", "end-1c")
            admin_contact = self.admin_entry.get()
            reg_link = self.reg_entry.get()
            test_link = self.link_entry.get()
            
            print(f"📝 Đang lưu:")
            print(f"  Welcome: {welcome_msg}")
            print(f"  Admin: {admin_contact}")
            print(f"  Reg: {reg_link}")
            print(f"  Link: {test_link}")
            
            # Lưu vào registry
            winreg.SetValueEx(self.registry_key, "WELCOME_MESSAGE", 0, winreg.REG_SZ, welcome_msg)
            winreg.SetValueEx(self.registry_key, "ADMIN_CONTACT", 0, winreg.REG_SZ, admin_contact)
            winreg.SetValueEx(self.registry_key, "REGISTRATION_LINK", 0, winreg.REG_SZ, reg_link)
            winreg.SetValueEx(self.registry_key, "LINK_1", 0, winreg.REG_SZ, test_link)
            
            # Thông báo thành công
            messagebox.showinfo("Thành Công! 🎉", "Cấu hình đã được lưu thành công!")
            self.status_label.configure(text="✅ Đã lưu thành công!", text_color="green")
            
            print("✅ Lưu thành công!")
            
        except Exception as e:
            error_msg = f"❌ Lỗi khi lưu: {e}"
            print(error_msg)
            messagebox.showerror("Lỗi! ❌", error_msg)
            self.status_label.configure(text="❌ Lỗi khi lưu!", text_color="red")
    
    def load_config(self):
        """Load cấu hình"""
        try:
            print("📖 Đang load cấu hình...")
            
            # Load từ registry
            try:
                welcome_msg = winreg.QueryValueEx(self.registry_key, "WELCOME_MESSAGE")[0]
                self.message_entry.delete("1.0", "end")
                self.message_entry.insert("1.0", welcome_msg)
                print(f"✅ Loaded welcome: {welcome_msg}")
            except:
                print("📝 Không có welcome message")
                
            try:
                admin_contact = winreg.QueryValueEx(self.registry_key, "ADMIN_CONTACT")[0]
                self.admin_entry.delete(0, "end")
                self.admin_entry.insert(0, admin_contact)
                print(f"✅ Loaded admin: {admin_contact}")
            except:
                print("📝 Không có admin contact")
                
            try:
                reg_link = winreg.QueryValueEx(self.registry_key, "REGISTRATION_LINK")[0]
                self.reg_entry.delete(0, "end")
                self.reg_entry.insert(0, reg_link)
                print(f"✅ Loaded reg: {reg_link}")
            except:
                print("📝 Không có registration link")
                
            try:
                test_link = winreg.QueryValueEx(self.registry_key, "LINK_1")[0]
                self.link_entry.delete(0, "end")
                self.link_entry.insert(0, test_link)
                print(f"✅ Loaded link: {test_link}")
            except:
                print("📝 Không có test link")
            
            self.status_label.configure(text="✅ Đã load thành công!", text_color="green")
            print("✅ Load thành công!")
            
        except Exception as e:
            error_msg = f"❌ Lỗi khi load: {e}"
            print(error_msg)
            self.status_label.configure(text="❌ Lỗi khi load!", text_color="red")
    
    def clear_all(self):
        """Xóa tất cả cấu hình"""
        try:
            # Xóa UI
            self.message_entry.delete("1.0", "end")
            self.admin_entry.delete(0, "end")
            self.reg_entry.delete(0, "end")
            self.link_entry.delete(0, "end")
            
            # Xóa registry
            try:
                winreg.DeleteValue(self.registry_key, "WELCOME_MESSAGE")
                winreg.DeleteValue(self.registry_key, "ADMIN_CONTACT")
                winreg.DeleteValue(self.registry_key, "REGISTRATION_LINK")
                winreg.DeleteValue(self.registry_key, "LINK_1")
            except:
                pass
            
            self.status_label.configure(text="🗑️ Đã xóa tất cả!", text_color="orange")
            print("🗑️ Đã xóa tất cả!")
            
        except Exception as e:
            print(f"❌ Lỗi khi xóa: {e}")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = SimpleTestGUI()
    app.run()
