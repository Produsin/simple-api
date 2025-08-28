import customtkinter as ctk
import threading
import json
import os
import time
from datetime import datetime
import requests
from config import LINKS, ADMIN_CONTACT, REGISTRATION_LINK

# Cấu hình theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class TelegramBotGUI:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("🤖 Telegram Bot Manager")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Biến trạng thái
        self.bot_running = False
        self.bot_thread = None
        self.bot_token = ""
        
        # Tạo giao diện
        self.create_widgets()
        self.load_config()
        
    def create_widgets(self):
        # Frame chính
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Header
        header_frame = ctk.CTkFrame(main_frame)
        header_frame.pack(fill="x", padx=10, pady=10)
        
        title_label = ctk.CTkLabel(
            header_frame, 
            text="🤖 TELEGRAM BOT MANAGER", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=10)
        
        # Frame cấu hình
        config_frame = ctk.CTkFrame(main_frame)
        config_frame.pack(fill="x", padx=10, pady=10)
        
        # Bot Token
        token_label = ctk.CTkLabel(config_frame, text="Bot Token:", font=ctk.CTkFont(size=14, weight="bold"))
        token_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        self.token_entry = ctk.CTkEntry(config_frame, placeholder_text="Nhập Bot Token từ @BotFather", width=400)
        self.token_entry.pack(padx=10, pady=(0, 10))
        
        # Nút điều khiển
        control_frame = ctk.CTkFrame(config_frame)
        control_frame.pack(fill="x", padx=10, pady=10)
        
        self.start_button = ctk.CTkButton(
            control_frame, 
            text="🚀 KHỞI ĐỘNG BOT", 
            command=self.start_bot,
            fg_color="green",
            hover_color="darkgreen",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.start_button.pack(side="left", padx=10, pady=10)
        
        self.stop_button = ctk.CTkButton(
            control_frame, 
            text="⏹️ DỪNG BOT", 
            command=self.stop_bot,
            fg_color="red",
            hover_color="darkred",
            font=ctk.CTkFont(size=16, weight="bold"),
            state="disabled"
        )
        self.stop_button.pack(side="left", padx=10, pady=10)
        
        # Trạng thái bot
        self.status_label = ctk.CTkLabel(
            control_frame, 
            text="🔴 BOT ĐANG DỪNG", 
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color="red"
        )
        self.status_label.pack(side="right", padx=20, pady=10)
        
        # Frame cấu hình link
        links_frame = ctk.CTkFrame(main_frame)
        links_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Tab view cho các cấu hình
        self.tabview = ctk.CTkTabview(links_frame)
        self.tabview.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Tab Links
        links_tab = self.tabview.add("🔗 Links 1-8")
        self.create_links_tab(links_tab)
        
        # Tab Admin & Registration
        admin_tab = self.tabview.add("👤 Admin & Đăng Ký")
        self.create_admin_tab(admin_tab)
        
        # Tab Logs
        logs_tab = self.tabview.add("📋 Logs")
        self.create_logs_tab(logs_tab)
        
    def create_links_tab(self, parent):
        # Frame cho links
        links_container = ctk.CTkScrollableFrame(parent)
        links_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Tạo 8 link entries
        self.link_entries = {}
        for i in range(1, 9):
            link_frame = ctk.CTkFrame(links_container)
            link_frame.pack(fill="x", padx=10, pady=5)
            
            link_label = ctk.CTkLabel(link_frame, text=f"Link {i}:", font=ctk.CTkFont(size=14, weight="bold"))
            link_label.pack(anchor="w", padx=10, pady=(10, 5))
            
            link_entry = ctk.CTkEntry(link_frame, placeholder_text=f"https://t.me/link{i}", width=400)
            link_entry.pack(padx=10, pady=(0, 10))
            
            self.link_entries[f'link{i}'] = link_entry
            
    def create_admin_tab(self, parent):
        # Admin contact
        admin_frame = ctk.CTkFrame(parent)
        admin_frame.pack(fill="x", padx=10, pady=10)
        
        admin_label = ctk.CTkLabel(admin_frame, text="Liên Hệ Admin:", font=ctk.CTkFont(size=14, weight="bold"))
        admin_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        self.admin_entry = ctk.CTkEntry(admin_frame, placeholder_text="https://t.me/admin_contact", width=400)
        self.admin_entry.pack(padx=10, pady=(0, 10))
        
        # Registration link
        reg_frame = ctk.CTkFrame(parent)
        reg_frame.pack(fill="x", padx=10, pady=10)
        
        reg_label = ctk.CTkLabel(reg_frame, text="Link Đăng Ký:", font=ctk.CTkFont(size=14, weight="bold"))
        reg_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        self.reg_entry = ctk.CTkEntry(reg_frame, placeholder_text="https://t.me/registration_link", width=400)
        self.reg_entry.pack(padx=10, pady=(0, 10))
        
        # Nút lưu cấu hình
        save_button = ctk.CTkButton(
            parent, 
            text="💾 LƯU CẤU HÌNH", 
            command=self.save_config,
            fg_color="blue",
            hover_color="darkblue",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        save_button.pack(pady=20)
        
    def create_logs_tab(self, parent):
        # Text area cho logs
        self.logs_text = ctk.CTkTextbox(parent, height=400)
        self.logs_text.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Nút clear logs
        clear_button = ctk.CTkButton(
            parent, 
            text="🗑️ XÓA LOGS", 
            command=self.clear_logs,
            fg_color="orange",
            hover_color="darkorange"
        )
        clear_button.pack(pady=10)
        
    def log_message(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        self.logs_text.insert("end", log_entry)
        self.logs_text.see("end")
        
    def clear_logs(self):
        self.logs_text.delete("1.0", "end")
        
    def load_config(self):
        try:
            # Load từ config.py
            for key, entry in self.link_entries.items():
                if key in LINKS:
                    entry.insert(0, LINKS[key])
                    
            if ADMIN_CONTACT:
                self.admin_entry.insert(0, ADMIN_CONTACT)
                
            if REGISTRATION_LINK:
                self.reg_entry.insert(0, REGISTRATION_LINK)
                
            self.log_message("✅ Đã tải cấu hình từ config.py")
        except Exception as e:
            self.log_message(f"❌ Lỗi khi tải cấu hình: {e}")
            
    def save_config(self):
        try:
            # Tạo config mới
            new_config = {
                'LINKS': {},
                'ADMIN_CONTACT': self.admin_entry.get(),
                'REGISTRATION_LINK': self.reg_entry.get()
            }
            
            for key, entry in self.link_entries.items():
                new_config['LINKS'][key] = entry.get()
            
            # Lưu vào file config.py
            config_content = f"""import os
from dotenv import load_dotenv

load_dotenv()

# Bot configuration
BOT_TOKEN = os.getenv('BOT_TOKEN')

# Links configuration
LINKS = {{
    'link1': '{new_config['LINKS'].get('link1', '')}',
    'link2': '{new_config['LINKS'].get('link2', '')}',
    'link3': '{new_config['LINKS'].get('link3', '')}',
    'link4': '{new_config['LINKS'].get('link4', '')}',
    'link5': '{new_config['LINKS'].get('link5', '')}',
    'link6': '{new_config['LINKS'].get('link6', '')}',
    'link7': '{new_config['LINKS'].get('link7', '')}',
    'link8': '{new_config['LINKS'].get('link8', '')}'
}}

# Admin contact
ADMIN_CONTACT = "{new_config['ADMIN_CONTACT']}"

# Registration link
REGISTRATION_LINK = "{new_config['REGISTRATION_LINK']}"
"""
            
            with open('config.py', 'w', encoding='utf-8') as f:
                f.write(config_content)
                
            self.log_message("✅ Đã lưu cấu hình thành công!")
            
        except Exception as e:
            self.log_message(f"❌ Lỗi khi lưu cấu hình: {e}")
            
    def start_bot(self):
        self.bot_token = self.token_entry.get().strip()
        
        if not self.bot_token:
            self.log_message("❌ Vui lòng nhập Bot Token!")
            return
            
        if self.bot_token == "your_bot_token_here":
            self.log_message("❌ Vui lòng nhập Bot Token thật từ @BotFather!")
            return
            
        self.bot_running = True
        self.bot_thread = threading.Thread(target=self.run_bot, daemon=True)
        self.bot_thread.start()
        
        # Cập nhật UI
        self.start_button.configure(state="disabled")
        self.stop_button.configure(state="normal")
        self.status_label.configure(text="🟢 BOT ĐANG CHẠY", text_color="green")
        
        self.log_message("🚀 Đang khởi động bot...")
        
    def stop_bot(self):
        self.bot_running = False
        
        # Cập nhật UI
        self.start_button.configure(state="normal")
        self.stop_button.configure(state="disabled")
        self.status_label.configure(text="🔴 BOT ĐANG DỪNG", text_color="red")
        
        self.log_message("⏹️ Đã dừng bot")
        
    def run_bot(self):
        """Chạy bot trong thread riêng"""
        try:
            from simple_bot import SimpleTelegramBot
            
            bot = SimpleTelegramBot(self.bot_token)
            self.log_message("✅ Bot đã khởi động thành công!")
            
            # Chạy bot với timeout để có thể dừng
            while self.bot_running:
                try:
                    updates = bot.get_updates()
                    if updates and updates.get('ok'):
                        for update in updates['result']:
                            bot.offset = update['update_id'] + 1
                            
                            if 'message' in update:
                                bot.handle_message(update['message'])
                                self.log_message(f"📨 Nhận tin nhắn từ user {update['message']['from']['id']}")
                            elif 'callback_query' in update:
                                bot.handle_callback_query(update['callback_query'])
                                self.log_message(f"🔘 Nhận callback từ user {update['callback_query']['from']['id']}")
                    
                    time.sleep(1)
                    
                except Exception as e:
                    self.log_message(f"⚠️ Lỗi trong quá trình xử lý: {e}")
                    time.sleep(5)
                    
        except Exception as e:
            self.log_message(f"❌ Lỗi khởi động bot: {e}")
            self.stop_bot()
            
    def run(self):
        self.log_message("🎉 Chào mừng đến với Telegram Bot Manager!")
        self.log_message("📝 Hướng dẫn sử dụng:")
        self.log_message("   1. Nhập Bot Token từ @BotFather")
        self.log_message("   2. Cấu hình các link trong tab 'Links 1-8'")
        self.log_message("   3. Cấu hình Admin & Link đăng ký")
        self.log_message("   4. Nhấn 'LƯU CẤU HÌNH' để lưu")
        self.log_message("   5. Nhấn 'KHỞI ĐỘNG BOT' để chạy")
        
        self.root.mainloop()

if __name__ == "__main__":
    app = TelegramBotGUI()
    app.run()
