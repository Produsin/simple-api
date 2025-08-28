import winreg
import json
import os
from datetime import datetime

def test_config_save_load():
    """Test việc lưu và load cấu hình"""
    print("🧪 Bắt đầu test cấu hình...")
    
    try:
        # Tạo registry key
        registry_key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\TelegramBotManager")
        print("✅ Đã tạo registry key")
        
        # Test data
        test_config = {
            'WELCOME_MESSAGE': '🎉 Test tin nhắn chào mừng!',
            'ADMIN_CONTACT': 'https://t.me/test_admin',
            'REGISTRATION_LINK': 'https://t.me/test_registration',
            'LINKS': {
                'link1': 'https://t.me/test_link1',
                'link2': 'https://t.me/test_link2',
                'link3': 'https://t.me/test_link3',
                'link4': 'https://t.me/test_link4',
                'link5': 'https://t.me/test_link5',
                'link6': 'https://t.me/test_link6',
                'link7': 'https://t.me/test_link7',
                'link8': 'https://t.me/test_link8'
            }
        }
        
        print("📝 Đang lưu cấu hình...")
        
        # Lưu config chính
        winreg.SetValueEx(registry_key, "WELCOME_MESSAGE", 0, winreg.REG_SZ, test_config['WELCOME_MESSAGE'])
        winreg.SetValueEx(registry_key, "ADMIN_CONTACT", 0, winreg.REG_SZ, test_config['ADMIN_CONTACT'])
        winreg.SetValueEx(registry_key, "REGISTRATION_LINK", 0, winreg.REG_SZ, test_config['REGISTRATION_LINK'])
        
        # Lưu links
        for link_id, url in test_config['LINKS'].items():
            link_num = link_id[4:]  # Lấy số từ 'link1' -> '1'
            winreg.SetValueEx(registry_key, f"LINK_{link_num}", 0, winreg.REG_SZ, url)
        
        print("✅ Đã lưu cấu hình thành công!")
        
        # Test load lại
        print("📖 Đang load cấu hình...")
        
        loaded_config = {}
        
        # Load config chính
        try:
            welcome_msg = winreg.QueryValueEx(registry_key, "WELCOME_MESSAGE")[0]
            loaded_config['WELCOME_MESSAGE'] = welcome_msg
            print(f"✅ Loaded WELCOME_MESSAGE: {welcome_msg}")
        except Exception as e:
            print(f"❌ Lỗi load WELCOME_MESSAGE: {e}")
            
        try:
            admin_contact = winreg.QueryValueEx(registry_key, "ADMIN_CONTACT")[0]
            loaded_config['ADMIN_CONTACT'] = admin_contact
            print(f"✅ Loaded ADMIN_CONTACT: {admin_contact}")
        except Exception as e:
            print(f"❌ Lỗi load ADMIN_CONTACT: {e}")
            
        try:
            reg_link = winreg.QueryValueEx(registry_key, "REGISTRATION_LINK")[0]
            loaded_config['REGISTRATION_LINK'] = reg_link
            print(f"✅ Loaded REGISTRATION_LINK: {reg_link}")
        except Exception as e:
            print(f"❌ Lỗi load REGISTRATION_LINK: {e}")
        
        # Load links
        loaded_config['LINKS'] = {}
        for i in range(1, 9):
            try:
                link_url = winreg.QueryValueEx(registry_key, f"LINK_{i}")[0]
                loaded_config['LINKS'][f'link{i}'] = link_url
                print(f"✅ Loaded LINK_{i}: {link_url}")
            except Exception as e:
                print(f"❌ Lỗi load LINK_{i}: {e}")
        
        # So sánh
        print("\n🔍 So sánh cấu hình:")
        print(f"WELCOME_MESSAGE: {'✅' if test_config['WELCOME_MESSAGE'] == loaded_config.get('WELCOME_MESSAGE') else '❌'}")
        print(f"ADMIN_CONTACT: {'✅' if test_config['ADMIN_CONTACT'] == loaded_config.get('ADMIN_CONTACT') else '❌'}")
        print(f"REGISTRATION_LINK: {'✅' if test_config['REGISTRATION_LINK'] == loaded_config.get('REGISTRATION_LINK') else '❌'}")
        
        links_match = True
        for i in range(1, 9):
            original = test_config['LINKS'][f'link{i}']
            loaded = loaded_config['LINKS'].get(f'link{i}')
            if original != loaded:
                links_match = False
                print(f"LINK_{i}: ❌ (Original: {original}, Loaded: {loaded})")
        
        if links_match:
            print("LINKS: ✅ Tất cả links khớp")
        
        print("\n🎉 Test hoàn thành!")
        
    except Exception as e:
        print(f"❌ Lỗi trong quá trình test: {e}")

if __name__ == "__main__":
    test_config_save_load()
