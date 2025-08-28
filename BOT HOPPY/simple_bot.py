import requests
import json
import time
from config import BOT_TOKEN, LINKS, ADMIN_CONTACT, REGISTRATION_LINK

class SimpleTelegramBot:
    def __init__(self, token):
        self.token = token
        self.base_url = f"https://api.telegram.org/bot{token}"
        self.offset = 0
    
    def get_updates(self):
        """Lấy các update mới từ Telegram"""
        url = f"{self.base_url}/getUpdates"
        params = {
            'offset': self.offset,
            'timeout': 30
        }
        try:
            response = requests.get(url, params=params)
            return response.json()
        except Exception as e:
            print(f"Lỗi khi lấy updates: {e}")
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
            print(f"Lỗi khi gửi tin nhắn: {e}")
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
            print(f"Lỗi khi trả lời callback: {e}")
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
                        'url': LINKS[f'link{link_num}']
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
            'url': ADMIN_CONTACT
        }])
        
        # Nút "LINK ĐĂNG KÝ"
        keyboard['inline_keyboard'].append([{
            'text': "LINK ĐĂNG KÝ",
            'url': REGISTRATION_LINK
        }])
        
        return keyboard
    
    def handle_message(self, message):
        """Xử lý tin nhắn"""
        chat_id = message['chat']['id']
        text = message.get('text', '')
        
        if text == '/start':
            welcome_message = "Vui lòng tham gia đầy đủ các link bên dưới để tiếp tục:"
            keyboard = self.create_keyboard()
            self.send_message(chat_id, welcome_message, keyboard)
        
        elif text == '/help':
            help_text = """
🤖 Bot Hướng Dẫn:

📋 Cách sử dụng:
1. Bấm vào các link 1-8 để tham gia
2. Sau khi tham gia xong, bấm nút "LINK ĐĂNG KÝ"
3. Nếu cần hỗ trợ, bấm "LIÊN HỆ ADMIN"

💡 Lưu ý: Nút "CHỌN 1 TRONG LINK Ở TRÊN ĐỂ ĐĂNG KÝ" chỉ để hiển thị, không thể bấm.
            """
            self.send_message(chat_id, help_text)
    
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
    
    def run(self):
        """Chạy bot"""
        print("🤖 Bot đang khởi động...")
        print("📱 Sử dụng /start để bắt đầu")
        print("❓ Sử dụng /help để xem hướng dẫn")
        print("🔄 Bot đang chạy... (Nhấn Ctrl+C để dừng)")
        
        while True:
            try:
                updates = self.get_updates()
                if updates and updates.get('ok'):
                    for update in updates['result']:
                        self.offset = update['update_id'] + 1
                        
                        if 'message' in update:
                            self.handle_message(update['message'])
                        elif 'callback_query' in update:
                            self.handle_callback_query(update['callback_query'])
                
                time.sleep(1)  # Đợi 1 giây trước khi kiểm tra lại
                
            except KeyboardInterrupt:
                print("\n🛑 Bot đã dừng.")
                break
            except Exception as e:
                print(f"Lỗi: {e}")
                time.sleep(5)  # Đợi 5 giây trước khi thử lại

def main():
    """Hàm chính"""
    if not BOT_TOKEN or BOT_TOKEN == "your_bot_token_here":
        print("❌ Vui lòng cấu hình BOT_TOKEN trong file .env")
        print("📝 Tạo file .env với nội dung: BOT_TOKEN=your_actual_token")
        return
    
    bot = SimpleTelegramBot(BOT_TOKEN)
    bot.run()

if __name__ == '__main__':
    main()
