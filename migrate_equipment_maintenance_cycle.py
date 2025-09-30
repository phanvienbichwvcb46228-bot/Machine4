
#!/usr/bin/env python3
"""
Script migration để chuyển dữ liệu từ cột location sang maintenance_cycle trong bảng equipment
"""

from main import app
from database import db
import models

def migrate_equipment_data():
    """Migration dữ liệu equipment: bỏ location, thêm maintenance_cycle"""
    with app.app_context():
        print("Đang thực hiện migration dữ liệu Equipment...")
        
        # Lấy tất cả thiết bị hiện có
        equipments = models.Equipment.query.all()
        
        for equipment in equipments:
            # Nếu chưa có maintenance_cycle, gán mặc định dựa trên machine_type hoặc tên thiết bị
            if not hasattr(equipment, 'maintenance_cycle') or not equipment.maintenance_cycle:
                if equipment.machine_type and equipment.machine_type.maintenance_cycle:
                    # Sử dụng maintenance_cycle từ machine_type nếu có
                    equipment.maintenance_cycle = equipment.machine_type.maintenance_cycle
                else:
                    # Gán mặc định dựa trên tên thiết bị
                    if any(keyword in equipment.name.lower() for keyword in ['nén khí', 'compressor']):
                        equipment.maintenance_cycle = "Hàng tháng"
                    elif any(keyword in equipment.name.lower() for keyword in ['cnc', 'tiện', 'phay']):
                        equipment.maintenance_cycle = "Hàng quý"
                    else:
                        equipment.maintenance_cycle = "Hàng tháng"
                
                print(f"Gán chu kỳ '{equipment.maintenance_cycle}' cho thiết bị: {equipment.name}")
        
        # Commit các thay đổi
        try:
            db.session.commit()
            print("Migration hoàn thành thành công!")
            
            # Thống kê sau migration
            print("\n=== THỐNG KÊ SAU MIGRATION ===")
            total_equipment = models.Equipment.query.count()
            print(f"Tổng số thiết bị: {total_equipment}")
            
            # Thống kê theo chu kỳ
            cycles = db.session.query(models.Equipment.maintenance_cycle, db.func.count(models.Equipment.id)).group_by(models.Equipment.maintenance_cycle).all()
            print("Phân bố chu kỳ kiểm tra:")
            for cycle, count in cycles:
                print(f"  - {cycle or 'Chưa xác định'}: {count} thiết bị")
                
        except Exception as e:
            db.session.rollback()
            print(f"Lỗi khi migration: {e}")

if __name__ == '__main__':
    migrate_equipment_data()
