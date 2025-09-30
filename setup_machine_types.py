#!/usr/bin/env python3
"""
Script thiết lập loại máy và gán cho thiết bị, tiêu chuẩn
"""

from main import app
from database import db
import models

def setup_machine_types():
    """Thiết lập loại máy và phân loại thiết bị, tiêu chuẩn"""
    with app.app_context():
        print("Thiết lập loại máy...")
        
        # 1. Tạo các loại máy
        machine_types_data = [
            {
                'code': 'COMPRESSOR',
                'name': 'Máy Nén Khí',
                'description': 'Các loại máy nén khí và thiết bị liên quan'
            },
            {
                'code': 'CNC',
                'name': 'Máy CNC',
                'description': 'Máy tiện, phay CNC điều khiển số'
            },
            {
                'code': 'MILLING',
                'name': 'Máy Phay',
                'description': 'Máy phay cơ khí và thiết bị gia công'
            }
        ]
        
        machine_types = {}
        for mt_data in machine_types_data:
            # Kiểm tra xem đã tồn tại chưa
            existing = models.MachineType.query.filter_by(code=mt_data['code']).first()
            if existing:
                machine_types[mt_data['code']] = existing
                print(f"Loại máy '{mt_data['name']}' đã tồn tại")
            else:
                machine_type = models.MachineType(**mt_data)
                db.session.add(machine_type)
                machine_types[mt_data['code']] = machine_type
                print(f"Đã tạo loại máy: {mt_data['name']}")
        
        db.session.flush()
        
        # 2. Gán loại máy cho thiết bị dựa trên tên/mã
        equipment_assignments = [
            {'equipment_code': 'AC-GA30-001', 'machine_type_code': 'COMPRESSOR'},  # Máy nén khí
            {'equipment_code': 'CNC-F21-002', 'machine_type_code': 'CNC'},         # Máy tiện CNC
            {'equipment_code': 'UNI-X6325-003', 'machine_type_code': 'MILLING'}   # Máy phay
        ]
        
        for assignment in equipment_assignments:
            equipment = models.Equipment.query.filter_by(code=assignment['equipment_code']).first()
            if equipment:
                machine_type = machine_types.get(assignment['machine_type_code'])
                if machine_type:
                    equipment.machine_type_id = machine_type.id
                    print(f"Đã gán thiết bị '{equipment.name}' cho loại máy '{machine_type.name}'")
        
        # 3. Tạo tiêu chuẩn theo loại máy cụ thể
        criteria_assignments = [
            # Tiêu chuẩn cho máy nén khí
            {
                'machine_type_code': 'COMPRESSOR',
                'criteria': [
                    {
                        'name': 'Kiểm tra áp suất nén',
                        'standard': 'Áp suất hoạt động 8-10 bar, không quá 12 bar',
                        'method': 'Đọc đồng hồ áp suất tại điểm ra và kiểm tra van an toàn',
                        'order': 1
                    },
                    {
                        'name': 'Kiểm tra hệ thống tách ẩm',
                        'standard': 'Nước tách ra < 10ml/giờ, van thoát nước hoạt động',
                        'method': 'Kiểm tra bình tách ẩm và test van thoát nước tự động',
                        'order': 2
                    }
                ]
            },
            # Tiêu chuẩn cho máy CNC
            {
                'machine_type_code': 'CNC',
                'criteria': [
                    {
                        'name': 'Kiểm tra độ chính xác định vị',
                        'standard': 'Sai số vị trí < ±0.01mm theo trục X, Y, Z',
                        'method': 'Sử dụng đồng hồ so và thước chuẩn để kiểm tra độ chính xác',
                        'order': 1
                    },
                    {
                        'name': 'Kiểm tra hệ thống làm mát',
                        'standard': 'Dòng chảy đều, nhiệt độ < 30°C, không có tạp chất',
                        'method': 'Kiểm tra lưu lượng và chất lượng dung dịch làm mát',
                        'order': 2
                    }
                ]
            },
            # Tiêu chuẩn cho máy phay
            {
                'machine_type_code': 'MILLING',
                'criteria': [
                    {
                        'name': 'Kiểm tra độ thẳng bàn máy',
                        'standard': 'Độ phẳng bàn máy < 0.02mm/300mm',
                        'method': 'Sử dụng thước chuẩn và đồng hồ so kiểm tra độ phẳng',
                        'order': 1
                    },
                    {
                        'name': 'Kiểm tra lực kẹp phôi',
                        'standard': 'Lực kẹp đủ để giữ phôi, không làm biến dạng',
                        'method': 'Test kẹp phôi với các kích thước khác nhau',
                        'order': 2
                    }
                ]
            }
        ]
        
        for assignment in criteria_assignments:
            machine_type = machine_types.get(assignment['machine_type_code'])
            if machine_type:
                for criteria_data in assignment['criteria']:
                    criteria = models.InspectionCriteria(
                        name=criteria_data['name'],
                        evaluation_standard=criteria_data['standard'],
                        evaluation_method=criteria_data['method'],
                        order=criteria_data['order'],
                        is_global=False
                    )
                    criteria.machine_types.append(machine_type)
                    db.session.add(criteria)
                    print(f"Đã tạo tiêu chuẩn '{criteria_data['name']}' cho loại máy '{machine_type.name}'")
        
        # 4. Đánh dấu một số tiêu chuẩn hiện tại là global
        existing_criteria = models.InspectionCriteria.query.filter_by(is_global=True).all()
        for criteria in existing_criteria[:2]:  # Chỉ 2 tiêu chuẩn đầu là global
            criteria.is_global = True
            print(f"Đánh dấu '{criteria.name}' là tiêu chuẩn global")
        
        # Tiêu chuẩn cuối cùng sẽ được gán cho một loại máy cụ thể
        if len(existing_criteria) > 2:
            last_criteria = existing_criteria[2]
            last_criteria.is_global = False
            compressor_type = machine_types.get('COMPRESSOR')
            if compressor_type:
                last_criteria.machine_types.append(compressor_type)
                print(f"Gán '{last_criteria.name}' cho loại máy nén khí")
        
        try:
            db.session.commit()
            print("✅ Thiết lập loại máy thành công!")
            
            # Hiển thị thống kê
            print("\n📊 Thống kê sau thiết lập:")
            print(f"- Số loại máy: {models.MachineType.query.count()}")
            print(f"- Số thiết bị có machine_type: {models.Equipment.query.filter(models.Equipment.machine_type_id.isnot(None)).count()}")
            print(f"- Số tiêu chuẩn global: {models.InspectionCriteria.query.filter_by(is_global=True).count()}")
            print(f"- Số tiêu chuẩn theo loại máy: {models.InspectionCriteria.query.filter_by(is_global=False).count()}")
            
            # Hiển thị chi tiết từng loại máy
            for machine_type in models.MachineType.query.all():
                equipment_count = len(machine_type.equipments)
                criteria_count = machine_type.criteria.count()
                print(f"  * {machine_type.name}: {equipment_count} thiết bị, {criteria_count} tiêu chuẩn")
                
        except Exception as e:
            db.session.rollback()
            print(f"❌ Lỗi: {e}")
            raise

if __name__ == '__main__':
    setup_machine_types()