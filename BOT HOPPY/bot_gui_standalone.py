import customtkinter as ctk
import threading
import json
import os
import time
import sys
import winreg
from datetime import datetime
import requests
from tkinter import messagebox

# Cấu hình theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Config mặc định tích hợp trong code
DEFAULT_CONFIG = {
    'LINKS': {
        'link1': 'https://t.me/link1',
        'link2': 'https://t.me/link2',
        'link3': 'https://t.me/link3',
        'link4': 'https://t.me/link4',
        'link5': 'https://t.me/link5',
        'link6': 'https://t.me/link6',
        'link7': 'https://t.me/link7',
        'link8': 'https://t.me/link8'
    },
    'ADMIN_CONTACT': 'https://t.me/admin_contact',
    'REGISTRATION_LINK': 'https://t.me/registration_link',
    'WELCOME_MESSAGE': 'Vui lòng tham gia đầy đủ các link bên dưới để tiếp tục:'
}

class SimpleTelegramBot:
    def __init__(self, token, config):
        self.token = token
        self.config = config
        self.base_url = f"https://api.telegram.org/bot{token}"
        self.offset = 0
    
    def get_updates(self):
        """Lấy các update mới từ Telegram"""
        url = f"{self.base_url}/getUpdates"
        params = {
            'offset': self.offset,
            'timeout': 30,
            'limit': 100  # Giới hạn số lượng updates mỗi lần
        }
        try:
            response = requests.get(url, params=params, timeout=35)
            if response.status_code == 200:
                return response.json()
            else:
                return None
        except Exception as e:
            return None
    
    def send_message(self, chat_id, text, reply_markup=None):
        """Gửi tin nhắn"""
        url = f"{self.base_url}/sendMessage"
        data = {
            'chat_id': chat_id,
            'text': text,
            'parse_mode': 'HTML'
        }
        if reply_markup:
            data['reply_markup'] = json.dumps(reply_markup)
        
        try:
            response = requests.post(url, json=data)
            return response.json()
        except Exception as e:
            return None
    
    def answer_callback_query(self, callback_query_id, text=None, show_alert=False):
        """Trả lời callback query"""
        url = f"{self.base_url}/answerCallbackQuery"
        data = {
            'callback_query_id': callback_query_id
        }
        if text:
            data['text'] = text
        if show_alert:
            data['show_alert'] = show_alert
        
        try:
            response = requests.post(url, json=data)
            return response.json()
        except Exception as e:
            return None
    
    def create_keyboard(self):
        """Tạo bàn phím với các nút"""
        keyboard = {
            'inline_keyboard': []
        }
        
        # Tạo 8 nút Link 1-8 (2 cột)
        for i in range(0, 8, 2):
            row = []
            for j in range(2):
                if i + j < 8:
                    link_num = i + j + 1
                    row.append({
                        'text': f"Link {link_num} ↗️",
                        'url': self.config['LINKS'][f'link{link_num}']
                    })
            keyboard['inline_keyboard'].append(row)
        
        # Nút "CHỌN 1 TRONG LINK Ở TRÊN ĐỂ ĐĂNG KÝ" (không thể bấm)
        keyboard['inline_keyboard'].append([{
            'text': "CHỌN 1 TRONG LINK Ở TRÊN ĐỂ ĐĂNG KÝ",
            'callback_data': "disabled_button"
        }])
        
        # Nút "LIÊN HỆ ADMIN"
        keyboard['inline_keyboard'].append([{
            'text': "LIÊN HỆ ADMIN",
            'url': self.config['ADMIN_CONTACT']
        }])
        
        # Nút "LINK ĐĂNG KÝ"
        keyboard['inline_keyboard'].append([{
            'text': "LINK ĐĂNG KÝ",
            'url': self.config['REGISTRATION_LINK']
        }])
        
        # Nút thống kê (không bấm được) - hiển thị số người dùng tháng này
        current_month = datetime.now().strftime("%Y-%m")
        current_month_users = 0
        
        if hasattr(self, 'gui') and hasattr(self.gui, 'user_stats'):
            current_month_users = len(self.gui.user_stats['monthly_stats'].get(current_month, []))
        
        keyboard['inline_keyboard'].append([{
            'text': f"📊 {current_month_users} người dùng tháng này",
            'callback_data': "stats_button"
        }])
        
        return keyboard
    
    def handle_message(self, message):
        """Xử lý tin nhắn"""
        chat_id = message['chat']['id']
        text = message.get('text', '')
        message_id = message.get('message_id', 0)
        
        # Kiểm tra xem có phải là tin nhắn cũ không
        if hasattr(self, '_processed_messages'):
            message_key = f"{chat_id}_{message_id}"
            if message_key in self._processed_messages:
                return  # Đã xử lý rồi, bỏ qua
            self._processed_messages.add(message_key)
        else:
            self._processed_messages = {f"{chat_id}_{message_id}"}
        
        # Giới hạn số lượng message đã xử lý để tránh memory leak
        if len(self._processed_messages) > 500:
            self._processed_messages.clear()
        
        if text == '/start':
            # Gửi tin nhắn chào mừng với keyboard (có nút thống kê)
            welcome_message = self.config['WELCOME_MESSAGE']  # CHỈ giữ tin nhắn chào mừng, KHÔNG có thống kê
            keyboard = self.create_keyboard()  # Keyboard này đã có nút thống kê
            
            result = self.send_message(chat_id, welcome_message, keyboard)
            
            if result and result.get('ok'):
                print(f"✅ Đã gửi tin nhắn chào mừng cho user {chat_id}")
                
                # Thêm user vào thống kê
                if hasattr(self, 'gui') and hasattr(self.gui, 'add_user_to_stats'):
                    self.gui.add_user_to_stats(chat_id)
                
            else:
                print(f"❌ Lỗi gửi tin nhắn cho user {chat_id}")
        
        elif text == '/help':
            help_text = """
🤖 Bot Hướng Dẫn:

📋 Cách sử dụng:
1. Bấm vào các link 1-8 để tham gia
2. Sau khi tham gia xong, bấm nút "LINK ĐĂNG KÝ"
3. Nếu cần hỗ trợ, bấm "LIÊN HỆ ADMIN"

💡 Lưu ý: Nút "CHỌN 1 TRONG LINK Ở TRÊN ĐỂ ĐĂNG KÝ" chỉ để hiển thị, không thể bấm.

📊 Lệnh khác:
• /stats - Xem thống kê người dùng
            """
            result = self.send_message(chat_id, help_text)
            if result and result.get('ok'):
                print(f"✅ Đã gửi tin nhắn help cho user {chat_id}")
            else:
                print(f"❌ Lỗi gửi tin nhắn help cho user {chat_id}")
        
        elif text == '/stats':
            # Hiển thị thống kê chi tiết
            current_month = datetime.now().strftime("%Y-%m")
            current_month_users = 0
            total_users = 0
            
            if hasattr(self, 'gui') and hasattr(self.gui, 'user_stats'):
                current_month_users = len(self.gui.user_stats['monthly_stats'].get(current_month, []))
                total_users = self.gui.user_stats['total_users']
            
            stats_message = f"""
📊 **THỐNG KÊ CHI TIẾT**

👥 **Tháng hiện tại ({current_month}):**
   • Số người dùng: **{current_month_users}**

🌟 **Tổng quan:**
   • Tổng người dùng: **{total_users}**

📈 **Lịch sử theo tháng:**
"""
            
            if hasattr(self, 'gui') and hasattr(self.gui, 'user_stats'):
                monthly_stats = self.gui.user_stats['monthly_stats']
                if monthly_stats:
                    # Sắp xếp theo tháng (mới nhất trước)
                    sorted_months = sorted(monthly_stats.keys(), reverse=True)
                    
                    for month in sorted_months[:6]:  # Hiển thị 6 tháng gần nhất
                        users = monthly_stats[month]
                        stats_message += f"   • {month}: **{len(users)}** người dùng\n"
                else:
                    stats_message += "   • Chưa có dữ liệu thống kê\n"
            
            stats_message += "\n💡 Sử dụng /start để tham gia!"
            
            result = self.send_message(chat_id, stats_message)
            if result and result.get('ok'):
                print(f"✅ Đã gửi thống kê cho user {chat_id}")
            else:
                print(f"❌ Lỗi gửi thống kê cho user {chat_id}")
    
    def handle_callback_query(self, callback_query):
        """Xử lý callback query"""
        callback_query_id = callback_query['id']
        data = callback_query.get('data', '')
        
        if data == "disabled_button":
            self.answer_callback_query(
                callback_query_id, 
                "Vui lòng chọn một link ở trên để đăng ký!", 
                show_alert=True
            )
        elif data == "stats_button":
            # Nút thống kê - hiển thị thông báo
            current_month = datetime.now().strftime("%Y-%m")
            current_month_users = 0
            total_users = 0
            
            if hasattr(self, 'gui') and hasattr(self.gui, 'user_stats'):
                current_month_users = len(self.gui.user_stats['monthly_stats'].get(current_month, []))
                total_users = self.gui.user_stats['total_users']
            
            stats_text = f"📊 THỐNG KÊ HIỆN TẠI:\n👥 Tháng {current_month}: {current_month_users} người dùng\n🌟 Tổng cộng: {total_users} người dùng"
            
            self.answer_callback_query(
                callback_query_id, 
                stats_text, 
                show_alert=True
            )

class TelegramBotGUI:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("🤖 Telegram Bot Manager")
        self.root.geometry("1100x800")
        self.root.resizable(True, True)
        
        # Biến trạng thái
        self.bot_running = False
        self.bot_thread = None
        self.bot_token = ""
        self.config = DEFAULT_CONFIG.copy()
        
        # Biến thống kê người dùng
        self.user_stats = {
            'total_users': 0,
            'monthly_stats': {},
            'user_history': []
        }
        
        # Timer để cập nhật thống kê tự động
        self.stats_update_timer = None
        
        # Khởi tạo registry
        self.init_registry()
        
        # Tạo giao diện
        self.create_widgets()
        
        # Load cấu hình
        self.load_config()
        
        # Cập nhật UI từ config đã load
        self.update_ui_from_config()
        
        # Khởi tạo thống kê
        self.refresh_stats()
        
        # Bắt đầu cập nhật thống kê tự động mỗi giờ
        self.start_auto_stats_update()
        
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
        
        # Tab Message
        message_tab = self.tabview.add("💬 Message")
        self.create_message_tab(message_tab)
        
        # Tab Links
        links_tab = self.tabview.add("🔗 Links 1-8")
        self.create_links_tab(links_tab)
        
        # Tab Admin & Registration
        admin_tab = self.tabview.add("👤 Admin & Đăng Ký")
        self.create_admin_tab(admin_tab)
        
        # Tab Statistics
        stats_tab = self.tabview.add("📊 Thống Kê")
        self.create_stats_tab(stats_tab)
        
        # Tab Logs
        logs_tab = self.tabview.add("📋 Logs")
        self.create_logs_tab(logs_tab)
        
    def create_message_tab(self, parent):
        # Welcome message
        message_frame = ctk.CTkFrame(parent)
        message_frame.pack(fill="x", padx=10, pady=10)
        
        message_label = ctk.CTkLabel(message_frame, text="Tin nhắn chào mừng:", font=ctk.CTkFont(size=14, weight="bold"))
        message_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        self.message_entry = ctk.CTkTextbox(message_frame, height=100, width=600)
        self.message_entry.pack(padx=10, pady=(0, 10))
        
        # Nút lưu tất cả
        save_all_button = ctk.CTkButton(
            message_frame, 
            text="💾 LƯU TẤT CẢ CẤU HÌNH", 
            command=self.save_all_config,
            fg_color="green",
            hover_color="darkgreen",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        save_all_button.pack(pady=20)
        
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
        # Bot Token
        token_frame = ctk.CTkFrame(parent)
        token_frame.pack(fill="x", padx=10, pady=10)
        
        token_label = ctk.CTkLabel(token_frame, text="🤖 Bot Token:", font=ctk.CTkFont(size=14, weight="bold"))
        token_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        self.token_entry = ctk.CTkEntry(token_frame, placeholder_text="1234567890:ABCdefGHIjklMNOpqrsTUVwxyz", width=400)
        self.token_entry.pack(padx=10, pady=(0, 10))
        
        # Test connection button
        test_conn_button = ctk.CTkButton(
            token_frame,
            text="🔗 TEST KẾT NỐI BOT",
            command=self.test_bot_connection,
            fg_color="blue",
            hover_color="darkblue",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        test_conn_button.pack(pady=5)
        
        # Auto reconnect checkbox
        self.auto_reconnect_var = ctk.BooleanVar(value=True)
        auto_reconnect_check = ctk.CTkCheckBox(
            token_frame,
            text="🔄 Tự động kết nối lại khi mất mạng",
            variable=self.auto_reconnect_var,
            font=ctk.CTkFont(size=12)
        )
        auto_reconnect_check.pack(pady=5)
        
        # Admin contact
        admin_frame = ctk.CTkFrame(parent)
        admin_frame.pack(fill="x", padx=10, pady=10)
        
        admin_label = ctk.CTkLabel(admin_frame, text="📞 Liên Hệ Admin:", font=ctk.CTkFont(size=14, weight="bold"))
        admin_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        self.admin_entry = ctk.CTkEntry(admin_frame, placeholder_text="https://t.me/admin_contact", width=400)
        self.admin_entry.pack(padx=10, pady=(0, 10))
        
        # Registration link
        reg_frame = ctk.CTkFrame(parent)
        reg_frame.pack(fill="x", padx=10, pady=10)
        
        reg_label = ctk.CTkLabel(reg_frame, text="🔗 Link Đăng Ký:", font=ctk.CTkFont(size=14, weight="bold"))
        reg_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        self.reg_entry = ctk.CTkEntry(reg_frame, placeholder_text="https://t.me/registration_link", width=400)
        self.reg_entry.pack(padx=10, pady=(0, 10))
        
    def create_stats_tab(self, parent):
        """Tạo tab thống kê người dùng"""
        # Frame chính cho thống kê
        stats_frame = ctk.CTkFrame(parent)
        stats_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Tiêu đề
        title_label = ctk.CTkLabel(
            stats_frame, 
            text="📊 THỐNG KÊ NGƯỜI DÙNG THEO THÁNG", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title_label.pack(pady=10)
        
        # Frame cho thống kê hiện tại
        current_stats_frame = ctk.CTkFrame(stats_frame)
        current_stats_frame.pack(fill="x", padx=10, pady=10)
        
        current_label = ctk.CTkLabel(
            current_stats_frame, 
            text="📈 Thống kê hiện tại:", 
            font=ctk.CTkFont(size=14, weight="bold")
        )
        current_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        # Hiển thị thống kê hiện tại
        self.current_month_label = ctk.CTkLabel(
            current_stats_frame, 
            text="Tháng hiện tại: 0 người dùng", 
            font=ctk.CTkFont(size=12)
        )
        self.current_month_label.pack(anchor="w", padx=20, pady=2)
        
        self.total_users_label = ctk.CTkLabel(
            current_stats_frame, 
            text="Tổng người dùng: 0", 
            font=ctk.CTkFont(size=12)
        )
        self.total_users_label.pack(anchor="w", padx=20, pady=2)
        
        # Frame cho lịch sử thống kê
        history_frame = ctk.CTkFrame(stats_frame)
        history_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        history_label = ctk.CTkLabel(
            history_frame, 
            text="📅 Lịch sử thống kê theo tháng:", 
            font=ctk.CTkFont(size=14, weight="bold")
        )
        history_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        # Text area hiển thị lịch sử
        self.stats_text = ctk.CTkTextbox(history_frame, height=300)
        self.stats_text.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Frame cho nút điều khiển
        button_frame = ctk.CTkFrame(stats_frame)
        button_frame.pack(fill="x", padx=10, pady=10)
        
        # Nút cập nhật thống kê
        refresh_button = ctk.CTkButton(
            button_frame, 
            text="🔄 CẬP NHẬT THỐNG KÊ", 
            command=self.refresh_stats,
            fg_color="green",
            hover_color="darkgreen",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        refresh_button.pack(side="left", padx=10, pady=10)
        
        # Nút xóa thống kê
        clear_stats_button = ctk.CTkButton(
            button_frame, 
            text="🗑️ XÓA THỐNG KÊ", 
            command=self.clear_stats,
            fg_color="red",
            hover_color="darkred",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        clear_stats_button.pack(side="left", padx=10, pady=10)
        
        # Nút xuất thống kê
        export_button = ctk.CTkButton(
            button_frame, 
            text="📤 XUẤT THỐNG KÊ", 
            command=self.export_stats,
            fg_color="blue",
            hover_color="darkblue",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        export_button.pack(side="right", padx=10, pady=10)
        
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
        
    def refresh_stats(self):
        """Cập nhật thống kê người dùng"""
        try:
            current_month = datetime.now().strftime("%Y-%m")
            current_month_users = len(self.user_stats['monthly_stats'].get(current_month, []))
            total_users = self.user_stats['total_users']
            
            # Cập nhật labels
            self.current_month_label.configure(text=f"Tháng hiện tại: {current_month_users} người dùng")
            self.total_users_label.configure(text=f"Tổng người dùng: {total_users}")
            
            # Hiển thị lịch sử thống kê
            self.display_stats_history()
            
            self.log_message("✅ Đã cập nhật thống kê thành công!")
            
        except Exception as e:
            self.log_message(f"❌ Lỗi khi cập nhật thống kê: {e}")
    
    def display_stats_history(self):
        """Hiển thị lịch sử thống kê"""
        try:
            self.stats_text.delete("1.0", "end")
            
            if not self.user_stats['monthly_stats']:
                self.stats_text.insert("end", "📊 Chưa có dữ liệu thống kê\n")
                return
            
            # Sắp xếp theo tháng (mới nhất trước)
            sorted_months = sorted(self.user_stats['monthly_stats'].keys(), reverse=True)
            
            for month in sorted_months:
                users = self.user_stats['monthly_stats'][month]
                user_count = len(users)
                
                # Hiển thị tháng và số người dùng
                month_display = f"📅 {month}: {user_count} người dùng\n"
                self.stats_text.insert("end", month_display)
                
                # Hiển thị danh sách người dùng (tối đa 10 người đầu)
                if users:
                    for i, user_id in enumerate(users[:10]):
                        self.stats_text.insert("end", f"   👤 User ID: {user_id}\n")
                    
                    if len(users) > 10:
                        self.stats_text.insert("end", f"   ... và {len(users) - 10} người dùng khác\n")
                
                self.stats_text.insert("end", "\n")
                
        except Exception as e:
            self.log_message(f"❌ Lỗi khi hiển thị thống kê: {e}")
    
    def clear_stats(self):
        """Xóa tất cả thống kê"""
        try:
            self.user_stats = {
                'total_users': 0,
                'monthly_stats': {},
                'user_history': []
            }
            
            self.current_month_label.configure(text="Tháng hiện tại: 0 người dùng")
            self.total_users_label.configure(text="Tổng người dùng: 0")
            self.stats_text.delete("1.0", "end")
            
            self.log_message("🗑️ Đã xóa tất cả thống kê!")
            
        except Exception as e:
            self.log_message(f"❌ Lỗi khi xóa thống kê: {e}")
    
    def export_stats(self):
        """Xuất thống kê ra file"""
        try:
            filename = f"telegram_bot_stats_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("🤖 TELEGRAM BOT - THỐNG KÊ NGƯỜI DÙNG\n")
                f.write("=" * 50 + "\n\n")
                
                f.write(f"📊 Tổng người dùng: {self.user_stats['total_users']}\n")
                f.write(f"📅 Thời gian xuất: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                
                if self.user_stats['monthly_stats']:
                    f.write("📈 THỐNG KÊ THEO THÁNG:\n")
                    f.write("-" * 30 + "\n")
                    
                    sorted_months = sorted(self.user_stats['monthly_stats'].keys(), reverse=True)
                    
                    for month in sorted_months:
                        users = self.user_stats['monthly_stats'][month]
                        f.write(f"\n📅 {month}: {len(users)} người dùng\n")
                        
                        for user_id in users:
                            f.write(f"   👤 User ID: {user_id}\n")
                else:
                    f.write("📊 Chưa có dữ liệu thống kê\n")
            
            self.log_message(f"📤 Đã xuất thống kê ra file: {filename}")
            
        except Exception as e:
            self.log_message(f"❌ Lỗi khi xuất thống kê: {e}")
    
    def add_user_to_stats(self, user_id):
        """Thêm người dùng vào thống kê"""
        try:
            current_month = datetime.now().strftime("%Y-%m")
            
            # Khởi tạo tháng nếu chưa có
            if current_month not in self.user_stats['monthly_stats']:
                self.user_stats['monthly_stats'][current_month] = []
            
            # Thêm user vào tháng hiện tại nếu chưa có
            if user_id not in self.user_stats['monthly_stats'][current_month]:
                self.user_stats['monthly_stats'][current_month].append(user_id)
                
                # Thêm vào lịch sử
                self.user_stats['user_history'].append({
                    'user_id': user_id,
                    'timestamp': datetime.now().isoformat(),
                    'month': current_month
                })
                
                # Cập nhật tổng số người dùng
                self.user_stats['total_users'] = len(set([
                    user_id for month_users in self.user_stats['monthly_stats'].values()
                    for user_id in month_users
                ]))
                
                # Cập nhật UI nếu đang hiển thị tab thống kê
                if hasattr(self, 'current_month_label'):
                    self.refresh_stats()
                    
        except Exception as e:
            self.log_message(f"⚠️ Lỗi khi thêm user vào thống kê: {e}")
    
    def start_auto_stats_update(self):
        """Bắt đầu cập nhật thống kê tự động mỗi giờ"""
        try:
            if self.stats_update_timer:
                self.stats_update_timer.cancel()
            
            # Cập nhật thống kê mỗi giờ (3600 giây)
            self.stats_update_timer = threading.Timer(3600.0, self.auto_update_stats)
            self.stats_update_timer.daemon = True
            self.stats_update_timer.start()
            
            self.log_message("🔄 Đã bật cập nhật thống kê tự động mỗi giờ")
            
        except Exception as e:
            self.log_message(f"⚠️ Lỗi khi bật cập nhật thống kê tự động: {e}")
    
    def auto_update_stats(self):
        """Cập nhật thống kê tự động"""
        try:
            self.refresh_stats()
            self.log_message("🔄 Đã cập nhật thống kê tự động")
            
            # Lập lịch cập nhật tiếp theo
            self.start_auto_stats_update()
            
        except Exception as e:
            self.log_message(f"⚠️ Lỗi khi cập nhật thống kê tự động: {e}")
    
    def stop_auto_stats_update(self):
        """Dừng cập nhật thống kê tự động"""
        try:
            if self.stats_update_timer:
                self.stats_update_timer.cancel()
                self.stats_update_timer = None
                self.log_message("⏹️ Đã dừng cập nhật thống kê tự động")
        except Exception as e:
            self.log_message(f"⚠️ Lỗi khi dừng cập nhật thống kê tự động: {e}")
        
    def init_registry(self):
        """Khởi tạo Windows Registry cho lưu cấu hình"""
        try:
            # Tạo key registry cho ứng dụng
            self.registry_key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, 
                                               r"Software\TelegramBotManager")
            print("✅ Đã khởi tạo Windows Registry")
            
        except Exception as e:
            print(f"❌ Lỗi khởi tạo Registry: {e}")
    
    def load_config(self):
        """Load cấu hình từ Windows Registry"""
        try:
            # Load config từ registry
            try:
                welcome_msg = winreg.QueryValueEx(self.registry_key, "WELCOME_MESSAGE")[0]
                self.config['WELCOME_MESSAGE'] = welcome_msg
                print(f"✅ Đã load tin nhắn chào mừng: {welcome_msg[:50]}...")
            except:
                print("📝 Sử dụng tin nhắn chào mừng mặc định")
            
            try:
                bot_token = winreg.QueryValueEx(self.registry_key, "BOT_TOKEN")[0]
                self.config['BOT_TOKEN'] = bot_token
                print(f"✅ Đã load bot token: {bot_token[:20]}..." if bot_token else "✅ Đã load bot token: (trống)")
            except:
                print("📝 Sử dụng bot token mặc định")
            
            try:
                auto_reconnect = winreg.QueryValueEx(self.registry_key, "AUTO_RECONNECT")[0]
                self.config['AUTO_RECONNECT'] = bool(auto_reconnect)
                print(f"✅ Đã load auto reconnect: {auto_reconnect}")
            except:
                print("📝 Sử dụng auto reconnect mặc định (True)")
                self.config['AUTO_RECONNECT'] = True
                
            try:
                admin_contact = winreg.QueryValueEx(self.registry_key, "ADMIN_CONTACT")[0]
                self.config['ADMIN_CONTACT'] = admin_contact
                print(f"✅ Đã load admin contact: {admin_contact}")
            except:
                print("📝 Sử dụng admin contact mặc định")
                
            try:
                reg_link = winreg.QueryValueEx(self.registry_key, "REGISTRATION_LINK")[0]
                self.config['REGISTRATION_LINK'] = reg_link
                print(f"✅ Đã load registration link: {reg_link}")
            except:
                print("📝 Sử dụng registration link mặc định")
            
            # Load links từ registry
            for i in range(1, 9):
                try:
                    link_url = winreg.QueryValueEx(self.registry_key, f"LINK_{i}")[0]
                    self.config['LINKS'][f'link{i}'] = link_url
                    print(f"✅ Đã load link {i}: {link_url}")
                except:
                    print(f"📝 Sử dụng link {i} mặc định")
            
            print("✅ Đã load cấu hình từ Windows Registry")
                
        except Exception as e:
            print(f"⚠️ Lỗi khi load cấu hình: {e}")
    
    def update_ui_from_config(self):
        """Cập nhật UI từ config đã load"""
        try:
            # Cập nhật message entry
            if hasattr(self, 'message_entry'):
                self.message_entry.delete("1.0", "end")
                self.message_entry.insert("1.0", self.config.get('WELCOME_MESSAGE', ''))
            
            # Cập nhật bot token
            if hasattr(self, 'token_entry') and self.config.get('BOT_TOKEN'):
                self.token_entry.delete(0, "end")
                self.token_entry.insert(0, self.config['BOT_TOKEN'])
            
            # Cập nhật auto reconnect
            if hasattr(self, 'auto_reconnect_var') and 'AUTO_RECONNECT' in self.config:
                self.auto_reconnect_var.set(self.config['AUTO_RECONNECT'])
            
            # Cập nhật link entries
            if hasattr(self, 'link_entries'):
                for key, entry in self.link_entries.items():
                    entry.delete(0, "end")
                    entry.insert(0, self.config['LINKS'].get(key, ''))
            
            # Cập nhật admin entry
            if hasattr(self, 'admin_entry'):
                self.admin_entry.delete(0, "end")
                self.admin_entry.insert(0, self.config.get('ADMIN_CONTACT', ''))
            
            # Cập nhật registration entry
            if hasattr(self, 'reg_entry'):
                self.reg_entry.delete(0, "end")
                self.reg_entry.insert(0, self.config.get('REGISTRATION_LINK', ''))
                
        except Exception as e:
            print(f"⚠️ Lỗi khi cập nhật UI: {e}")
            
    def test_bot_connection(self):
        """Test kết nối bot với token"""
        try:
            token = self.token_entry.get().strip()
            if not token:
                messagebox.showwarning("Cảnh báo! ⚠️", "Vui lòng nhập Bot Token trước khi test!")
                return
            
            self.log_message("🔗 Đang test kết nối bot...")
            
            # Test API call
            url = f"https://api.telegram.org/bot{token}/getMe"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('ok'):
                    bot_info = data['result']
                    bot_name = bot_info.get('first_name', 'Unknown')
                    bot_username = bot_info.get('username', 'Unknown')
                    
                    success_msg = f"✅ KẾT NỐI THÀNH CÔNG!\n\n"
                    success_msg += f"🤖 Tên Bot: {bot_name}\n"
                    success_msg += f"📝 Username: @{bot_username}\n"
                    success_msg += f"🆔 Bot ID: {bot_info.get('id', 'Unknown')}\n\n"
                    success_msg += "Bot đã sẵn sàng để sử dụng!"
                    
                    self.log_message(f"✅ Kết nối thành công với bot: {bot_name} (@{bot_username})")
                    messagebox.showinfo("Thành Công! 🎉", success_msg)
                else:
                    raise Exception("API trả về lỗi")
            else:
                raise Exception(f"HTTP {response.status_code}")
                
        except Exception as e:
            error_msg = f"❌ Lỗi kết nối: {e}"
            self.log_message(error_msg)
            messagebox.showerror(
                "Lỗi Kết Nối! ❌", 
                f"Không thể kết nối với bot!\n\nLỗi: {e}\n\nVui lòng kiểm tra:\n• Token có đúng không\n• Kết nối internet\n• Bot có hoạt động không"
            )
    
    def save_all_config(self):
        """Lưu tất cả cấu hình từ tất cả các tab vào Windows Registry"""
        try:
            print("🔧 Bắt đầu lưu cấu hình...")
            
            # Cập nhật config từ tất cả các trường
            # 1. Lưu tin nhắn chào mừng
            welcome_message = self.message_entry.get("1.0", "end-1c")
            self.config['WELCOME_MESSAGE'] = welcome_message
            print(f"📝 Welcome message: {welcome_message[:50]}...")
            
            # 2. Lưu tất cả các link
            for key, entry in self.link_entries.items():
                link_url = entry.get()
                self.config['LINKS'][key] = link_url
                print(f"📝 {key}: {link_url}")
            
            # 3. Lưu bot token và auto reconnect
            bot_token = self.token_entry.get().strip()
            auto_reconnect = self.auto_reconnect_var.get()
            self.config['BOT_TOKEN'] = bot_token
            self.config['AUTO_RECONNECT'] = auto_reconnect
            print(f"📝 Bot Token: {bot_token[:20]}..." if bot_token else "📝 Bot Token: (trống)")
            print(f"📝 Auto Reconnect: {auto_reconnect}")
            
            # 4. Lưu admin contact và registration link
            admin_contact = self.admin_entry.get()
            registration_link = self.reg_entry.get()
            self.config['ADMIN_CONTACT'] = admin_contact
            self.config['REGISTRATION_LINK'] = registration_link
            print(f"📝 Admin: {admin_contact}")
            print(f"📝 Registration: {registration_link}")
            
            # Lưu vào Windows Registry
            print("💾 Đang lưu vào Windows Registry...")
            
            # Lưu config chính
            winreg.SetValueEx(self.registry_key, "WELCOME_MESSAGE", 0, winreg.REG_SZ, welcome_message)
            winreg.SetValueEx(self.registry_key, "BOT_TOKEN", 0, winreg.REG_SZ, bot_token)
            winreg.SetValueEx(self.registry_key, "AUTO_RECONNECT", 0, winreg.REG_DWORD, 1 if auto_reconnect else 0)
            winreg.SetValueEx(self.registry_key, "ADMIN_CONTACT", 0, winreg.REG_SZ, admin_contact)
            winreg.SetValueEx(self.registry_key, "REGISTRATION_LINK", 0, winreg.REG_SZ, registration_link)
            
            # Lưu links
            for link_id, url in self.config['LINKS'].items():
                link_num = link_id[4:]  # Lấy số từ 'link1' -> '1'
                winreg.SetValueEx(self.registry_key, f"LINK_{link_num}", 0, winreg.REG_SZ, url)
                print(f"💾 Đã lưu LINK_{link_num}: {url}")
            
            # Thông báo thành công
            success_msg = "CẤU HÌNH ĐÃ ĐƯỢC LƯU THÀNH CÔNG!\n\n"
            success_msg += "✅ Bot Token đã được lưu\n"
            success_msg += "✅ Cài đặt Auto Reconnect đã được lưu\n"
            success_msg += "✅ Tin nhắn chào mừng đã được lưu\n"
            success_msg += "✅ Tất cả 8 link đã được lưu\n"
            success_msg += "✅ Thông tin Admin đã được lưu\n"
            success_msg += "✅ Link đăng ký đã được lưu\n\n"
            success_msg += "Cấu hình được lưu trong Windows Registry và sẽ được giữ lại khi khởi động lại ứng dụng."
            
            self.log_message("✅ CẤU HÌNH ĐÃ ĐƯỢC LƯU THÀNH CÔNG VÀO WINDOWS REGISTRY!")
            print("✅ CẤU HÌNH ĐÃ ĐƯỢC LƯU THÀNH CÔNG VÀO WINDOWS REGISTRY!")
            
            # Hiển thị popup thông báo thành công
            messagebox.showinfo("Thành Công! 🎉", success_msg)
            
        except Exception as e:
            error_msg = f"❌ Lỗi khi lưu cấu hình: {e}"
            self.log_message(error_msg)
            print(error_msg)
            
            # Hiển thị popup thông báo lỗi
            messagebox.showerror(
                "Lỗi! ❌", 
                f"Không thể lưu cấu hình!\n\nLỗi: {e}\n\nVui lòng thử lại."
            )
            
    def start_bot(self):
        self.bot_token = self.token_entry.get().strip()
        
        if not self.bot_token:
            self.log_message("❌ Vui lòng nhập Bot Token!")
            messagebox.showwarning("Cảnh báo! ⚠️", "Vui lòng nhập Bot Token trước khi khởi động!")
            return
            
        if self.bot_token == "your_bot_token_here":
            self.log_message("❌ Vui lòng nhập Bot Token thật từ @BotFather!")
            messagebox.showwarning("Cảnh báo! ⚠️", "Vui lòng nhập Bot Token thật từ @BotFather!")
            return
        
        # Kiểm tra auto reconnect
        auto_reconnect = self.auto_reconnect_var.get()
        
        self.bot_running = True
        self.bot_thread = threading.Thread(target=self.run_bot, daemon=True, args=(auto_reconnect,))
        self.bot_thread.start()
        
        # Cập nhật UI
        self.start_button.configure(state="disabled")
        self.stop_button.configure(state="normal")
        self.status_label.configure(text="🟢 BOT ĐANG CHẠY", text_color="green")
        
        # Khởi động lại cập nhật thống kê tự động
        self.start_auto_stats_update()
        
        reconnect_status = "với Auto Reconnect" if auto_reconnect else "không có Auto Reconnect"
        self.log_message(f"🚀 Đang khởi động bot {reconnect_status}...")
        
        if auto_reconnect:
            self.log_message("🔄 Auto Reconnect: Bot sẽ tự động kết nối lại khi mất mạng")
        
    def stop_bot(self):
        self.bot_running = False
        
        # Dừng cập nhật thống kê tự động
        self.stop_auto_stats_update()
        
        # Cập nhật UI
        self.start_button.configure(state="normal")
        self.stop_button.configure(state="disabled")
        self.status_label.configure(text="🔴 BOT ĐANG DỪNG", text_color="red")
        
        self.log_message("⏹️ Đã dừng bot")
        
    def run_bot(self, auto_reconnect=True):
        """Chạy bot trong thread riêng với auto reconnect"""
        try:
            bot = SimpleTelegramBot(self.bot_token, self.config)
            # Truyền reference đến GUI để bot có thể cập nhật thống kê
            bot.gui = self
            self.log_message("✅ Bot đã khởi động thành công!")
            
            consecutive_errors = 0
            max_retries = 10 if auto_reconnect else 1
            processed_updates = set()  # Theo dõi các update đã xử lý
            
            # Chạy bot với timeout để có thể dừng
            while self.bot_running:
                try:
                    updates = bot.get_updates()
                    if updates and updates.get('ok'):
                        consecutive_errors = 0  # Reset error count on success
                        
                        for update in updates['result']:
                            update_id = update['update_id']
                            
                            # Kiểm tra xem update này đã được xử lý chưa
                            if update_id in processed_updates:
                                continue
                            
                            # Đánh dấu update này đã được xử lý
                            processed_updates.add(update_id)
                            
                            # Cập nhật offset để không nhận lại update này
                            bot.offset = update_id + 1
                            
                            try:
                                if 'message' in update:
                                    bot.handle_message(update['message'])
                                    user_id = update['message']['from']['id']
                                    self.log_message(f"📨 Đã xử lý tin nhắn từ user {user_id}")
                                elif 'callback_query' in update:
                                    bot.handle_callback_query(update['callback_query'])
                                    user_id = update['callback_query']['from']['id']
                                    self.log_message(f"🔘 Đã xử lý callback từ user {user_id}")
                            except Exception as update_error:
                                self.log_message(f"⚠️ Lỗi xử lý update {update_id}: {update_error}")
                            
                            # Giới hạn số lượng update đã xử lý để tránh memory leak
                            if len(processed_updates) > 1000:
                                processed_updates.clear()
                    
                    time.sleep(1)
                    
                except Exception as e:
                    consecutive_errors += 1
                    error_msg = f"⚠️ Lỗi kết nối ({consecutive_errors}/{max_retries}): {e}"
                    self.log_message(error_msg)
                    
                    if auto_reconnect and consecutive_errors < max_retries:
                        wait_time = min(consecutive_errors * 5, 30)  # Tăng thời gian chờ theo số lỗi
                        self.log_message(f"🔄 Tự động kết nối lại sau {wait_time} giây...")
                        time.sleep(wait_time)
                    else:
                        if consecutive_errors >= max_retries:
                            self.log_message("❌ Đã vượt quá số lần thử kết nối, dừng bot")
                        else:
                            self.log_message("❌ Auto Reconnect bị tắt, dừng bot")
                        break
                    
        except Exception as e:
            self.log_message(f"❌ Lỗi khởi động bot: {e}")
            self.stop_bot()
            
    def run(self):
        self.log_message("🎉 Chào mừng đến với Telegram Bot Manager!")
        self.log_message("📝 Hướng dẫn sử dụng:")
        self.log_message("   1. Nhập Bot Token từ @BotFather")
        self.log_message("   2. Tùy chỉnh tin nhắn chào mừng trong tab 'Message'")
        self.log_message("   3. Cấu hình các link trong tab 'Links 1-8'")
        self.log_message("   4. Cấu hình Admin & Link đăng ký")
        self.log_message("   5. Nhấn 'LƯU TẤT CẢ CẤU HÌNH' để lưu")
        self.log_message("   6. Nhấn 'KHỞI ĐỘNG BOT' để chạy")
        self.log_message("")
        self.log_message("💡 Lưu ý: Cấu hình được lưu trong Windows Registry!")
        self.log_message("   Không tạo file config bên ngoài, chỉ 1 file exe duy nhất.")
        self.log_message("   Khi lưu thành công sẽ hiển thị popup thông báo!")
        
        self.root.mainloop()

if __name__ == "__main__":
    app = TelegramBotGUI()
    app.run()
