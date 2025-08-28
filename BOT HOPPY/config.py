import os
from dotenv import load_dotenv

load_dotenv()

# Bot configuration
BOT_TOKEN = os.getenv('BOT_TOKEN')

# Links configuration
LINKS = {
    'link1': 'https://t.me/link1',
    'link2': 'https://t.me/link2', 
    'link3': 'https://t.me/link3',
    'link4': 'https://t.me/link4',
    'link5': 'https://t.me/link5',
    'link6': 'https://t.me/link6',
    'link7': 'https://t.me/link7',
    'link8': 'https://t.me/link8'
}

# Admin contact
ADMIN_CONTACT = "https://t.me/admin_contact"

# Registration link
REGISTRATION_LINK = "https://t.me/registration_link"
