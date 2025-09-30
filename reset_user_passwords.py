
#!/usr/bin/env python3
"""
Script để reset mật khẩu của tất cả user về dạng chuỗi thường
"""

from main import app
from database import db
import models

def reset_user_passwords():
    """Reset mật khẩu của tất cả user về dạng chuỗi thường"""
    with app.app_context():
        try:
            # Lấy tất cả user
            users = models.User.query.all()
            
            print(f"Tìm thấy {len(users)} người dùng:")
            
            for user in users:
                print(f"\nUser: {user.username}")
                print(f"Mật khẩu hiện tại: {user.password}")
                
                # Kiểm tra xem mật khẩu có phải là hash không (thường bắt đầu bằng pbkdf2:sha256 hoặc scrypt)
                if user.password and ('pbkdf2' in user.password or 'scrypt' in user.password or len(user.password) > 50):
                    print(f"Phát hiện mật khẩu đã mã hóa cho user {user.username}")
                    
                    # Đặt mật khẩu mặc định cho user này
                    if user.role == 'admin':
                        new_password = 'admin123'
                    else:
                        new_password = '123456'
                    
                    user.set_password(new_password)
                    print(f"Đã reset mật khẩu thành: {new_password}")
                else:
                    print(f"Mật khẩu của user {user.username} đã ở dạng chuỗi thường")
            
            # Commit thay đổi
            db.session.commit()
            print("\n=== RESET MẬT KHẨU HOÀN THÀNH ===")
            print("Mật khẩu mặc định:")
            print("- Admin: admin123")
            print("- User thường: 123456")
            print("Vui lòng đăng nhập và đổi mật khẩu mới!")
            
        except Exception as e:
            db.session.rollback()
            print(f"Lỗi khi reset mật khẩu: {e}")

if __name__ == '__main__':
    reset_user_passwords()
