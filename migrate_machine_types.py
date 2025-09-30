#!/usr/bin/env python3
"""
Script chuyển đổi dữ liệu từ machine_group string sang cấu trúc MachineType chuẩn
"""

from main import app
from database import db
import models

def migrate_to_machine_types():
    """Chuyển đổi dữ liệu từ machine_group sang MachineType"""
    with app.app_context():
        print("Bắt đầu chuyển đổi dữ liệu...")
        
        # Tạo bảng mới nếu chưa có
        db.create_all()
        
        # 1. Thu thập tất cả machine_group từ Equipment và InspectionCriteria
        equipment_groups = set()
        criteria_groups = set()
        
        for equipment in models.Equipment.query.all():
            if equipment.machine_group and equipment.machine_group.strip():
                equipment_groups.add(equipment.machine_group.strip())
        
        for criteria in models.InspectionCriteria.query.all():
            if criteria.machine_group and criteria.machine_group.strip():
                criteria_groups.add(criteria.machine_group.strip())
        
        all_groups = equipment_groups.union(criteria_groups)
        print(f"Tìm thấy {len(all_groups)} loại máy: {', '.join(all_groups)}")
        
        # 2. Tạo các MachineType records
        machine_type_mapping = {}
        for group_name in all_groups:
            # Kiểm tra xem đã tồn tại chưa
            existing = models.MachineType.query.filter_by(name=group_name).first()
            if existing:
                machine_type_mapping[group_name] = existing
                print(f"MachineType '{group_name}' đã tồn tại")
                continue
            
            # Tạo code từ name
            code = group_name.replace(' ', '_').upper()
            # Đảm bảo code là duy nhất
            counter = 1
            original_code = code
            while models.MachineType.query.filter_by(code=code).first():
                code = f"{original_code}_{counter}"
                counter += 1
            
            machine_type = models.MachineType(
                code=code,
                name=group_name,
                description=f"Loại máy {group_name}"
            )
            db.session.add(machine_type)
            machine_type_mapping[group_name] = machine_type
            print(f"Đã tạo MachineType: {group_name} (code: {code})")
        
        db.session.flush()  # Để lấy ID
        
        # 3. Cập nhật Equipment để sử dụng machine_type_id
        updated_equipment = 0
        for equipment in models.Equipment.query.all():
            if equipment.machine_group and equipment.machine_group.strip():
                machine_type = machine_type_mapping.get(equipment.machine_group.strip())
                if machine_type:
                    equipment.machine_type_id = machine_type.id
                    updated_equipment += 1
        
        print(f"Đã cập nhật {updated_equipment} thiết bị với machine_type_id")
        
        # 4. Cập nhật InspectionCriteria
        updated_criteria = 0
        global_criteria = 0
        
        for criteria in models.InspectionCriteria.query.all():
            if criteria.machine_group and criteria.machine_group.strip():
                # Gán cho loại máy cụ thể
                machine_type = machine_type_mapping.get(criteria.machine_group.strip())
                if machine_type:
                    criteria.machine_types.append(machine_type)
                    updated_criteria += 1
            else:
                # Không có machine_group -> là tiêu chuẩn global
                criteria.is_global = True
                global_criteria += 1
        
        print(f"Đã cập nhật {updated_criteria} tiêu chuẩn với machine_type")
        print(f"Đã đánh dấu {global_criteria} tiêu chuẩn là global")
        
        # 5. Commit tất cả thay đổi
        try:
            db.session.commit()
            print("✅ Chuyển đổi dữ liệu thành công!")
            
            # Hiển thị thống kê
            print("\n📊 Thống kê sau chuyển đổi:")
            print(f"- Số loại máy: {models.MachineType.query.count()}")
            print(f"- Số thiết bị có machine_type: {models.Equipment.query.filter(models.Equipment.machine_type_id.isnot(None)).count()}")
            print(f"- Số thiết bị chưa có machine_type: {models.Equipment.query.filter(models.Equipment.machine_type_id.is_(None)).count()}")
            print(f"- Số tiêu chuẩn global: {models.InspectionCriteria.query.filter_by(is_global=True).count()}")
            print(f"- Số tiêu chuẩn theo loại máy: {models.InspectionCriteria.query.filter_by(is_global=False).count()}")
            
        except Exception as e:
            db.session.rollback()
            print(f"❌ Lỗi khi commit: {e}")
            raise

if __name__ == '__main__':
    migrate_to_machine_types()