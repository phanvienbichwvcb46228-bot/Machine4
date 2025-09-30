#!/usr/bin/env python3
"""
Script để khởi tạo hệ thống phân quyền
- Tạo tài khoản admin mặc định
- Tạo các bộ phận mẫu
- Gán thiết bị vào bộ phận
"""

from main import app
from database import db
import models

def init_auth_system():
    """Khởi tạo hệ thống phân quyền"""
    with app.app_context():
        # Kiểm tra xem đã có admin chưa
        admin_exists = models.User.query.filter_by(role='admin').first()
        if admin_exists:
            print("Hệ thống phân quyền đã được khởi tạo trước đó.")
            return
        
        print("Đang khởi tạo hệ thống phân quyền...")
        
        # Tạo bộ phận mẫu
        dept1 = models.Department()
        dept1.code = "SX-A"
        dept1.name = "Xưởng sản xuất A"
        dept1.description = "Xưởng sản xuất chính - khu vực A"
        
        dept2 = models.Department()
        dept2.code = "SX-B"
        dept2.name = "Xưởng sản xuất B"
        dept2.description = "Xưởng sản xuất phụ - khu vực B"
        
        dept3 = models.Department()
        dept3.code = "KT"
        dept3.name = "Bộ phận kỹ thuật"
        dept3.description = "Bộ phận kỹ thuật và bảo dưỡng"
        
        db.session.add_all([dept1, dept2, dept3])
        db.session.flush()  # Để lấy ID
        
        # Tạo tài khoản admin mặc định
        admin = models.User()
        admin.username = "admin"
        admin.set_password("admin123")  # Mật khẩu mặc định
        admin.full_name = "Quản trị viên"
        admin.role = "admin"
        admin.is_active = True
        
        db.session.add(admin)
        
        # Tạo tài khoản user mẫu cho mỗi bộ phận
        user1 = models.User()
        user1.username = "user_sx_a"
        user1.set_password("123456")
        user1.full_name = "Nhân viên SX A"
        user1.role = "user"
        user1.department_id = dept1.id
        user1.is_active = True
        
        user2 = models.User()
        user2.username = "user_sx_b"
        user2.set_password("123456")
        user2.full_name = "Nhân viên SX B"
        user2.role = "user"
        user2.department_id = dept2.id
        user2.is_active = True
        
        user3 = models.User()
        user3.username = "user_kt"
        user3.set_password("123456")
        user3.full_name = "Kỹ thuật viên"
        user3.role = "user"
        user3.department_id = dept3.id
        user3.is_active = True
        
        db.session.add_all([user1, user2, user3])
        
        # Gán thiết bị vào các bộ phận
        equipments = models.Equipment.query.all()
        if equipments:
            # Chia đều thiết bị cho các bộ phận
            for i, equipment in enumerate(equipments):
                if i % 3 == 0:
                    equipment.department_id = dept1.id
                elif i % 3 == 1:
                    equipment.department_id = dept2.id
                else:
                    equipment.department_id = dept3.id
        
        db.session.commit()
        
        print("Đã khởi tạo hệ thống phân quyền thành công!")
        print("\n=== Thông tin đăng nhập ===")
        print("Tài khoản Admin:")
        print("  - Username: admin")
        print("  - Password: admin123")
        print("\nTài khoản User mẫu:")
        print("  - Username: user_sx_a / Password: 123456 (Xưởng SX A)")
        print("  - Username: user_sx_b / Password: 123456 (Xưởng SX B)")
        print("  - Username: user_kt / Password: 123456 (Kỹ thuật)")
        print("\nĐã tạo 3 bộ phận:")
        print("  - SX-A: Xưởng sản xuất A")
        print("  - SX-B: Xưởng sản xuất B")
        print("  - KT: Bộ phận kỹ thuật")
        print("\nĐã phân bổ thiết bị cho các bộ phận.")

if __name__ == '__main__':
    init_auth_system()
