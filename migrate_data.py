#!/usr/bin/env python3
"""
Script để migration dữ liệu từ machine_group sang MachineType
"""

from main import app
from database import db
import models

def migrate_data():
    """Migration dữ liệu từ machine_group sang MachineType"""
    with app.app_context():
        print("Đang thực hiện migration dữ liệu...")
        
        # Tạo các loại máy dựa trên machine_group hiện có
        machine_groups = set()
        
        # Lấy machine_group từ Equipment
        for equipment in models.Equipment.query.all():
            if equipment.machine_group:
                machine_groups.add(equipment.machine_group)
        
        # Lấy machine_group từ InspectionCriteria
        for criteria in models.InspectionCriteria.query.all():
            if criteria.machine_group:
                machine_groups.add(criteria.machine_group)
        
        print(f"Tìm thấy {len(machine_groups)} nhóm máy: {machine_groups}")
        
        # Tạo MachineType cho mỗi machine_group
        machine_type_map = {}
        for group in machine_groups:
            existing = models.MachineType.query.filter_by(name=group).first()
            if not existing:
                machine_type = models.MachineType()
                machine_type.code = group.replace(' ', '_').upper()
                machine_type.name = group
                machine_type.description = f"Loại máy {group}"
                machine_type.maintenance_cycle = "Hàng tháng"
                db.session.add(machine_type)
                db.session.flush()
                machine_type_map[group] = machine_type
                print(f"Tạo loại máy: {group}")
            else:
                machine_type_map[group] = existing
                print(f"Loại máy đã tồn tại: {group}")
        
        # Tạo một số loại máy cơ bản nếu chưa có
        basic_types = [
            {"code": "COMPRESSOR", "name": "Máy nén khí", "description": "Các loại máy nén khí"},
            {"code": "CNC_MACHINE", "name": "Máy CNC", "description": "Máy điều khiển số CNC"},
            {"code": "MILLING", "name": "Máy phay", "description": "Các loại máy phay"},
            {"code": "GENERAL", "name": "Thiết bị chung", "description": "Thiết bị chung không phân loại"}
        ]
        
        for type_data in basic_types:
            existing = models.MachineType.query.filter_by(code=type_data["code"]).first()
            if not existing:
                machine_type = models.MachineType()
                machine_type.code = type_data["code"]
                machine_type.name = type_data["name"]
                machine_type.description = type_data["description"]
                machine_type.maintenance_cycle = "Hàng tháng"
                db.session.add(machine_type)
                db.session.flush()
                machine_type_map[type_data["name"]] = machine_type
                print(f"Tạo loại máy cơ bản: {type_data['name']}")
            else:
                machine_type_map[type_data["name"]] = existing
        
        # Gán machine_type_id cho Equipment dựa vào machine_group hoặc tên thiết bị
        for equipment in models.Equipment.query.all():
            if equipment.machine_type_id is None:
                machine_type = None
                
                if equipment.machine_group and equipment.machine_group in machine_type_map:
                    machine_type = machine_type_map[equipment.machine_group]
                else:
                    # Gán dựa trên tên thiết bị
                    if "Nén Khí" in equipment.name or "nén khí" in equipment.name:
                        machine_type = machine_type_map.get("Máy nén khí")
                    elif "CNC" in equipment.name or "cnc" in equipment.name.lower():
                        machine_type = machine_type_map.get("Máy CNC") 
                    elif "Phay" in equipment.name or "phay" in equipment.name:
                        machine_type = machine_type_map.get("Máy phay")
                    else:
                        machine_type = machine_type_map.get("Thiết bị chung")
                
                if machine_type:
                    equipment.machine_type_id = machine_type.id
                    print(f"Gán thiết bị '{equipment.name}' vào loại máy '{machine_type.name}'")
        
        # Liên kết InspectionCriteria với MachineType
        for criteria in models.InspectionCriteria.query.all():
            if criteria.machine_group:
                if criteria.machine_group in machine_type_map:
                    machine_type = machine_type_map[criteria.machine_group]
                    if machine_type not in criteria.machine_types:
                        criteria.machine_types.append(machine_type)
                        print(f"Liên kết hạng mục '{criteria.name}' với loại máy '{machine_type.name}'")
            else:
                # Đặt làm global nếu không có machine_group
                criteria.is_global = True
                print(f"Đặt hạng mục '{criteria.name}' làm global")
        
        db.session.commit()
        print("Migration hoàn thành!")
        
        # Thống kê sau migration
        print("\n=== THỐNG KÊ SAU MIGRATION ===")
        print(f"Tổng số loại máy: {models.MachineType.query.count()}")
        print(f"Thiết bị có loại máy: {models.Equipment.query.filter(models.Equipment.machine_type_id.isnot(None)).count()}")
        print(f"Thiết bị chưa phân loại: {models.Equipment.query.filter(models.Equipment.machine_type_id.is_(None)).count()}")
        print(f"Hạng mục global: {models.InspectionCriteria.query.filter_by(is_global=True).count()}")
        print(f"Hạng mục theo loại máy: {models.InspectionCriteria.query.filter_by(is_global=False).count()}")

if __name__ == '__main__':
    migrate_data()