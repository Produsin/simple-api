import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from config import BOT_TOKEN, LINKS, ADMIN_CONTACT, REGISTRATION_LINK

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

def create_main_keyboard():
    """Tạo bàn phím chính với các nút Link 1-8"""
    keyboard = []
    
    # Tạo 8 nút Link 1-8 (2 cột)
    for i in range(0, 8, 2):
        row = []
        for j in range(2):
            if i + j < 8:
                link_num = i + j + 1
                row.append(InlineKeyboardButton(
                    f"Link {link_num} ↗️",
                    url=LINKS[f'link{link_num}']
                ))
        keyboard.append(row)
    
    # Nút "CHỌN 1 TRONG LINK Ở TRÊN ĐỂ ĐĂNG KÝ" (không thể bấm)
    keyboard.append([InlineKeyboardButton(
        "CHỌN 1 TRONG LINK Ở TRÊN ĐỂ ĐĂNG KÝ",
        callback_data="disabled_button"
    )])
    
    # Nút "LIÊN HỆ ADMIN"
    keyboard.append([InlineKeyboardButton(
        "LIÊN HỆ ADMIN",
        url=ADMIN_CONTACT
    )])
    
    # Nút "LINK ĐĂNG KÝ"
    keyboard.append([InlineKeyboardButton(
        "LINK ĐĂNG KÝ",
        url=REGISTRATION_LINK
    )])
    
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Xử lý lệnh /start"""
    welcome_message = "Vui lòng tham gia đầy đủ các link bên dưới để tiếp tục:"
    
    await update.message.reply_text(
        welcome_message,
        reply_markup=create_main_keyboard()
    )

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Xử lý callback từ các nút"""
    query = update.callback_query
    await query.answer()
    
    if query.data == "disabled_button":
        # Nút bị vô hiệu hóa - không làm gì cả
        await query.answer("Vui lòng chọn một link ở trên để đăng ký!", show_alert=True)
    
    # Các nút khác sẽ mở URL trực tiếp, không cần xử lý ở đây

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Xử lý lệnh /help"""
    help_text = """
🤖 Bot Hướng Dẫn:

📋 Cách sử dụng:
1. Bấm vào các link 1-8 để tham gia
2. Sau khi tham gia xong, bấm nút "LINK ĐĂNG KÝ"
3. Nếu cần hỗ trợ, bấm "LIÊN HỆ ADMIN"

💡 Lưu ý: Nút "CHỌN 1 TRONG LINK Ở TRÊN ĐỂ ĐĂNG KÝ" chỉ để hiển thị, không thể bấm.
    """
    await update.message.reply_text(help_text)

async def main():
    """Hàm chính khởi chạy bot"""
    # Tạo application
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Thêm handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(button_callback))
    
    # Khởi chạy bot
    print("🤖 Bot đang khởi động...")
    print("📱 Sử dụng /start để bắt đầu")
    print("❓ Sử dụng /help để xem hướng dẫn")
    
    await application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    import asyncio
    asyncio.run(main())
