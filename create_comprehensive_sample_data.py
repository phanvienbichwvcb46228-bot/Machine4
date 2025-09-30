
#!/usr/bin/env python3
"""
Script để tạo tối thiểu 5 bản ghi cho mỗi bảng trong CSDL
"""

from main import app
from database import db
import models
from datetime import datetime, date, timedelta
import random

def create_comprehensive_sample_data():
    """Tạo tối thiểu 5 bản ghi cho mỗi bảng"""
    with app.app_context():
        print("Đang tạo dữ liệu mẫu toàn diện...")
        
        # 1. Tạo ít nhất 5 Department
        departments_data = [
            {'code': 'SX-A', 'name': 'Xưởng Sản Xuất A', 'description': 'Xưởng sản xuất chính - máy CNC và gia công cơ khí'},
            {'code': 'SX-B', 'name': 'Xưởng Sản Xuất B', 'description': 'Xưởng sản xuất phụ - máy phay và tiện'},
            {'code': 'KT', 'name': 'Phòng Kỹ Thuật', 'description': 'Phòng kỹ thuật và thiết kế sản phẩm'},
            {'code': 'BT', 'name': 'Bộ phận Bảo Trì', 'description': 'Bộ phận bảo trì và sửa chữa thiết bị'},
            {'code': 'QC', 'name': 'Kiểm Tra Chất Lượng', 'description': 'Bộ phận kiểm tra chất lượng sản phẩm'},
            {'code': 'KH', 'name': 'Kho Hàng', 'description': 'Bộ phận quản lý kho hàng và vật tư'},
            {'code': 'HC', 'name': 'Hành Chính', 'description': 'Phòng hành chính nhân sự'}
        ]
        
        departments = {}
        for dept_data in departments_data:
            existing = models.Department.query.filter_by(code=dept_data['code']).first()
            if existing:
                departments[dept_data['code']] = existing
            else:
                dept = models.Department(**dept_data)
                db.session.add(dept)
                departments[dept_data['code']] = dept
                print(f"Đã tạo bộ phận: {dept_data['name']}")
        
        db.session.flush()
        
        # 2. Tạo ít nhất 5 MachineType
        machine_types_data = [
            {
                'code': 'COMPRESSOR',
                'name': 'Máy Nén Khí',
                'description': 'Các loại máy nén khí và thiết bị khí nén',
                'maintenance_cycle': 'Hàng tháng',
                'general_content': 'Kiểm tra định kỳ hệ thống nén khí, áp suất, nhiệt độ'
            },
            {
                'code': 'CNC_MACHINE',
                'name': 'Máy CNC',
                'description': 'Máy tiện, phay CNC điều khiển số',
                'maintenance_cycle': 'Hàng tuần',
                'general_content': 'Bảo dưỡng hệ thống điều khiển và cơ khí CNC'
            },
            {
                'code': 'MILLING',
                'name': 'Máy Phay',
                'description': 'Máy phay cơ khí và thiết bị gia công',
                'maintenance_cycle': '2 tuần',
                'general_content': 'Kiểm tra độ chính xác và hệ thống truyền động'
            },
            {
                'code': 'LATHE',
                'name': 'Máy Tiện',
                'description': 'Máy tiện cơ khí truyền thống',
                'maintenance_cycle': 'Hàng tháng',
                'general_content': 'Bảo dưỡng trục chính và hệ thống dao tiện'
            },
            {
                'code': 'DRILL_PRESS',
                'name': 'Máy Khoan',
                'description': 'Máy khoan đứng và máy khoan bàn',
                'maintenance_cycle': '3 tuần',
                'general_content': 'Kiểm tra độ chính xác khoan và hệ thống kẹp'
            },
            {
                'code': 'GRINDER',
                'name': 'Máy Mài',
                'description': 'Máy mài phẳng và máy mài tròn',
                'maintenance_cycle': '2 tuần',
                'general_content': 'Kiểm tra đá mài và hệ thống làm mát'
            },
            {
                'code': 'CONVEYOR',
                'name': 'Băng Tải',
                'description': 'Hệ thống băng tải và vận chuyển',
                'maintenance_cycle': 'Hàng tháng',
                'general_content': 'Kiểm tra băng tải, động cơ và hệ thống điều khiển'
            }
        ]
        
        machine_types = {}
        for mt_data in machine_types_data:
            existing = models.MachineType.query.filter_by(code=mt_data['code']).first()
            if existing:
                machine_types[mt_data['code']] = existing
            else:
                machine_type = models.MachineType(**mt_data)
                db.session.add(machine_type)
                machine_types[mt_data['code']] = machine_type
                print(f"Đã tạo loại máy: {mt_data['name']}")
        
        db.session.flush()
        
        # 3. Tạo ít nhất 5 User
        users_data = [
            {'username': 'admin', 'password': 'admin123', 'full_name': 'Quản trị viên', 'role': 'admin', 'department': None},
            {'username': 'user_sx_a', 'password': '123456', 'full_name': 'Nguyễn Văn An', 'role': 'user', 'department': 'SX-A'},
            {'username': 'user_sx_b', 'password': '123456', 'full_name': 'Trần Thị Bình', 'role': 'user', 'department': 'SX-B'},
            {'username': 'user_kt', 'password': '123456', 'full_name': 'Lê Văn Cường', 'role': 'user', 'department': 'KT'},
            {'username': 'user_bt', 'password': '123456', 'full_name': 'Phạm Thị Dung', 'role': 'user', 'department': 'BT'},
            {'username': 'user_qc', 'password': '123456', 'full_name': 'Hoàng Văn Em', 'role': 'user', 'department': 'QC'},
            {'username': 'user_kh', 'password': '123456', 'full_name': 'Vũ Thị Phương', 'role': 'user', 'department': 'KH'},
            {'username': 'user_hc', 'password': '123456', 'full_name': 'Đỗ Văn Giang', 'role': 'user', 'department': 'HC'}
        ]
        
        for user_data in users_data:
            existing = models.User.query.filter_by(username=user_data['username']).first()
            if not existing:
                user = models.User()
                user.username = user_data['username']
                user.set_password(user_data['password'])
                user.full_name = user_data['full_name']
                user.role = user_data['role']
                if user_data['department']:
                    user.department_id = departments[user_data['department']].id
                user.is_active = True
                db.session.add(user)
                print(f"Đã tạo user: {user_data['username']}")
        
        db.session.flush()
        
        # 4. Tạo ít nhất 15 Equipment (nhiều hơn 5 để đa dạng)
        equipments_data = [
            # Máy nén khí
            {'name': 'Máy Nén Khí Atlas Copco GA30', 'code': 'AC-GA30-001', 'description': 'Máy nén khí trục vít 30HP', 'location': 'Xưởng SX A', 'maintenance_cycle': 'Hàng tháng', 'machine_type': 'COMPRESSOR', 'department': 'SX-A'},
            {'name': 'Máy Nén Khí Hitachi 45HP', 'code': 'HT-45-002', 'description': 'Máy nén khí công suất lớn', 'location': 'Khu vực trung tâm', 'maintenance_cycle': 'Hàng tháng', 'machine_type': 'COMPRESSOR', 'department': 'BT'},
            
            # Máy CNC
            {'name': 'Máy Tiện CNC Fanuc 21i', 'code': 'CNC-F21-001', 'description': 'Máy tiện CNC điều khiển số Fanuc', 'location': 'Xưởng SX A', 'maintenance_cycle': 'Hàng tuần', 'machine_type': 'CNC_MACHINE', 'department': 'SX-A'},
            {'name': 'Máy Phay CNC Siemens 840D', 'code': 'CNC-S840-002', 'description': 'Máy phay CNC 3 trục Siemens', 'location': 'Xưởng SX B', 'maintenance_cycle': 'Hàng tuần', 'machine_type': 'CNC_MACHINE', 'department': 'SX-B'},
            {'name': 'Trung Tâm Gia Công CNC Mazak', 'code': 'CNC-MZ-003', 'description': 'Trung tâm gia công 5 trục Mazak', 'location': 'Xưởng SX A', 'maintenance_cycle': 'Hàng tuần', 'machine_type': 'CNC_MACHINE', 'department': 'SX-A'},
            
            # Máy phay
            {'name': 'Máy Phay Universal X6325', 'code': 'UNI-X6325-001', 'description': 'Máy phay vạn năng X6325', 'location': 'Xưởng SX B', 'maintenance_cycle': '2 tuần', 'machine_type': 'MILLING', 'department': 'SX-B'},
            {'name': 'Máy Phay Đứng XA7140', 'code': 'XA7140-002', 'description': 'Máy phay đứng cao cấp', 'location': 'Xưởng SX B', 'maintenance_cycle': '2 tuần', 'machine_type': 'MILLING', 'department': 'SX-B'},
            
            # Máy tiện
            {'name': 'Máy Tiện Thông Thường T620', 'code': 'T620-001', 'description': 'Máy tiện cơ khí truyền thống', 'location': 'Xưởng SX B', 'maintenance_cycle': 'Hàng tháng', 'machine_type': 'LATHE', 'department': 'SX-B'},
            {'name': 'Máy Tiện Ren C6136', 'code': 'C6136-002', 'description': 'Máy tiện ren chuyên dụng', 'location': 'Xưởng SX A', 'maintenance_cycle': 'Hàng tháng', 'machine_type': 'LATHE', 'department': 'SX-A'},
            
            # Máy khoan
            {'name': 'Máy Khoan Đứng Z3040', 'code': 'Z3040-001', 'description': 'Máy khoan đứng công nghiệp', 'location': 'Xưởng SX A', 'maintenance_cycle': '3 tuần', 'machine_type': 'DRILL_PRESS', 'department': 'SX-A'},
            {'name': 'Máy Khoan Bàn Z4016', 'code': 'Z4016-002', 'description': 'Máy khoan bàn nhỏ gọn', 'location': 'Phòng KT', 'maintenance_cycle': '3 tuần', 'machine_type': 'DRILL_PRESS', 'department': 'KT'},
            
            # Máy mài
            {'name': 'Máy Mài Phẳng M7130', 'code': 'M7130-001', 'description': 'Máy mài phẳng độ chính xác cao', 'location': 'Xưởng SX A', 'maintenance_cycle': '2 tuần', 'machine_type': 'GRINDER', 'department': 'SX-A'},
            {'name': 'Máy Mài Tròn M1320', 'code': 'M1320-002', 'description': 'Máy mài tròn ngoài', 'location': 'Xưởng SX B', 'maintenance_cycle': '2 tuần', 'machine_type': 'GRINDER', 'department': 'SX-B'},
            
            # Băng tải
            {'name': 'Băng Tải Chính BT-001', 'code': 'BT-001', 'description': 'Băng tải chính dây chuyền sản xuất', 'location': 'Dây chuyền 1', 'maintenance_cycle': 'Hàng tháng', 'machine_type': 'CONVEYOR', 'department': 'SX-A'},
            {'name': 'Băng Tải Phụ BT-002', 'code': 'BT-002', 'description': 'Băng tải phụ khu vực đóng gói', 'location': 'Khu đóng gói', 'maintenance_cycle': 'Hàng tháng', 'machine_type': 'CONVEYOR', 'department': 'KH'}
        ]
        
        equipments = []
        for eq_data in equipments_data:
            existing = models.Equipment.query.filter_by(code=eq_data['code']).first()
            if not existing:
                equipment = models.Equipment()
                equipment.name = eq_data['name']
                equipment.code = eq_data['code']
                equipment.description = eq_data['description']
                equipment.location = eq_data['location']
                equipment.maintenance_cycle = eq_data['maintenance_cycle']
                equipment.machine_type_id = machine_types[eq_data['machine_type']].id
                equipment.department_id = departments[eq_data['department']].id
                db.session.add(equipment)
                equipments.append(equipment)
                print(f"Đã tạo thiết bị: {eq_data['name']}")
        
        db.session.flush()
        
        # 5. Tạo ít nhất 20 InspectionCriteria (global + specific)
        global_criteria_data = [
            {'name': 'Kiểm tra độ rung động cơ', 'standard': 'Độ rung không vượt quá 3.5mm/s theo ISO 10816', 'method': 'Đo bằng máy đo độ rung tại 4 điểm trên động cơ', 'order': 1},
            {'name': 'Kiểm tra nhiệt độ động cơ', 'standard': 'Nhiệt độ vỏ động cơ không vượt quá 80°C', 'method': 'Đo bằng súng nhiệt kế hồng ngoại', 'order': 2},
            {'name': 'Kiểm tra tiếng ồn bất thường', 'standard': 'Không có tiếng ồn bất thường, tiếng kêu lạ', 'method': 'Nghe bằng tai và sử dụng ống nghe cơ khí', 'order': 3},
            {'name': 'Kiểm tra mức dầu bôi trơn', 'standard': 'Mức dầu trong khoảng MIN-MAX trên thước đo', 'method': 'Quan sát thước đo dầu khi máy dừng ít nhất 15 phút', 'order': 4},
            {'name': 'Kiểm tra chất lượng dầu', 'standard': 'Dầu trong, không có cặn bẩn, không có nước', 'method': 'Quan sát màu sắc, độ trong và lấy mẫu kiểm tra', 'order': 5},
            {'name': 'Kiểm tra hệ thống tuần hoàn dầu', 'standard': 'Áp suất dầu 2-4 bar, không rò rỉ', 'method': 'Đọc đồng hồ áp suất và kiểm tra rò rỉ', 'order': 6},
            {'name': 'Kiểm tra nút dừng khẩn cấp', 'standard': 'Nút Emergency Stop hoạt động bình thường', 'method': 'Nhấn nút và kiểm tra máy dừng ngay lập tức', 'order': 7},
            {'name': 'Kiểm tra cảm biến an toàn', 'standard': 'Tất cả cảm biến hoạt động đúng chức năng', 'method': 'Test từng cảm biến và kiểm tra tín hiệu phản hồi', 'order': 8},
            {'name': 'Kiểm tra hệ thống báo động', 'standard': 'Còi báo và đèn báo hoạt động bình thường', 'method': 'Kích hoạt thử nghiệm hệ thống báo động', 'order': 9},
            {'name': 'Kiểm tra điện áp vào', 'standard': 'Điện áp 380V ±5%, cân bằng 3 pha', 'method': 'Đo bằng đồng hồ vạn năng tại tủ điện chính', 'order': 10}
        ]
        
        # Tạo global criteria
        for criteria_data in global_criteria_data:
            existing = models.InspectionCriteria.query.filter_by(name=criteria_data['name']).first()
            if not existing:
                criteria = models.InspectionCriteria()
                criteria.name = criteria_data['name']
                criteria.evaluation_standard = criteria_data['standard']
                criteria.evaluation_method = criteria_data['method']
                criteria.order = criteria_data['order']
                criteria.is_global = True
                db.session.add(criteria)
                print(f"Đã tạo tiêu chí global: {criteria_data['name']}")
        
        # Tạo specific criteria cho từng loại máy
        specific_criteria_data = [
            # CNC Machine specific
            {'machine_type': 'CNC_MACHINE', 'name': 'Kiểm tra độ chính xác vị trí dao', 'standard': 'Độ lệch vị trí dao không quá ±0.01mm', 'method': 'Sử dụng đồng hồ so kiểm tra vị trí dao', 'order': 11},
            {'machine_type': 'CNC_MACHINE', 'name': 'Kiểm tra hệ thống tự động thay dao', 'standard': 'Thời gian thay dao không quá 5 giây', 'method': 'Chạy chu trình thay dao tự động và đo thời gian', 'order': 12},
            {'machine_type': 'CNC_MACHINE', 'name': 'Kiểm tra hệ thống làm mát CNC', 'standard': 'Áp suất dung dịch làm mát 3-5 bar', 'method': 'Kiểm tra áp suất và chất lượng dung dịch', 'order': 13},
            
            # Compressor specific
            {'machine_type': 'COMPRESSOR', 'name': 'Kiểm tra áp suất khí nén', 'standard': 'Áp suất làm việc 6-8 bar', 'method': 'Đọc đồng hồ áp suất tại đầu ra', 'order': 14},
            {'machine_type': 'COMPRESSOR', 'name': 'Kiểm tra bộ lọc khí', 'standard': 'Bộ lọc sạch, không bị tắc', 'method': 'Quan sát và đo độ chênh áp qua bộ lọc', 'order': 15},
            {'machine_type': 'COMPRESSOR', 'name': 'Kiểm tra van an toàn', 'standard': 'Van an toàn mở ở áp suất 10 bar', 'method': 'Test van an toàn theo quy trình', 'order': 16},
            
            # Milling specific
            {'machine_type': 'MILLING', 'name': 'Kiểm tra độ vuông góc trục chính', 'standard': 'Độ vuông góc < 0.02mm/300mm', 'method': 'Sử dụng thước vuông chuẩn và đồng hồ so', 'order': 17},
            {'machine_type': 'MILLING', 'name': 'Kiểm tra độ song song bàn máy', 'standard': 'Độ song song < 0.01mm/500mm', 'method': 'Đo bằng đồng hồ so và khối chuẩn', 'order': 18},
            
            # Lathe specific
            {'machine_type': 'LATHE', 'name': 'Kiểm tra độ đồng tâm trục chính', 'standard': 'Độ đồng tâm < 0.01mm', 'method': 'Sử dụng đồng hồ so kiểm tra tại đầu trục', 'order': 19},
            {'machine_type': 'LATHE', 'name': 'Kiểm tra độ song song ray trượt', 'standard': 'Độ song song < 0.02mm/1000mm', 'method': 'Đo bằng thước thẳng và đồng hồ so', 'order': 20},
            
            # Grinder specific
            {'machine_type': 'GRINDER', 'name': 'Kiểm tra đá mài', 'standard': 'Đá mài không có vết nứt, cân bằng tốt', 'method': 'Quan sát bằng mắt và kiểm tra độ rung', 'order': 21},
            {'machine_type': 'GRINDER', 'name': 'Kiểm tra hệ thống làm mát mài', 'standard': 'Dung dịch làm mát sạch, lưu lượng đủ', 'method': 'Kiểm tra chất lượng và lưu lượng dung dịch', 'order': 22}
        ]
        
        for criteria_data in specific_criteria_data:
            existing = models.InspectionCriteria.query.filter_by(name=criteria_data['name']).first()
            if not existing:
                criteria = models.InspectionCriteria()
                criteria.name = criteria_data['name']
                criteria.evaluation_standard = criteria_data['standard']
                criteria.evaluation_method = criteria_data['method']
                criteria.order = criteria_data['order']
                criteria.is_global = False
                machine_type = machine_types[criteria_data['machine_type']]
                criteria.machine_types.append(machine_type)
                db.session.add(criteria)
                print(f"Đã tạo tiêu chí cho {criteria_data['machine_type']}: {criteria_data['name']}")
        
        db.session.flush()
        
        # 6. Tạo ít nhất 10 InspectionRecord
        all_equipments = models.Equipment.query.all()
        inspectors = ['Nguyễn Văn An', 'Trần Thị Bình', 'Lê Văn Cường', 'Phạm Thị Dung', 'Hoàng Văn Em']
        
        inspection_records = []
        for i in range(12):  # Tạo 12 bản ghi kiểm tra
            equipment = random.choice(all_equipments)
            inspector = random.choice(inspectors)
            days_ago = random.randint(1, 90)
            
            record = models.InspectionRecord()
            record.equipment_id = equipment.id
            record.inspection_date = datetime.now() - timedelta(days=days_ago)
            record.inspector_name = inspector
            record.notes = f'Kiểm tra định kỳ thiết bị {equipment.code} - lần {i+1}'
            db.session.add(record)
            inspection_records.append(record)
            print(f"Đã tạo bản ghi kiểm tra cho thiết bị: {equipment.code}")
        
        db.session.flush()
        
        # 7. Tạo ít nhất 30 InspectionResult
        all_criteria = models.InspectionCriteria.query.all()
        
        # Dữ liệu mẫu cho kết quả
        sample_issues = [
            '', # OK case
            'Độ rung cao hơn bình thường',
            'Nhiệt độ hơi cao',
            'Có tiếng ồn lạ nhẹ',
            'Mức dầu thấp',
            'Dầu hơi đục',
            'Áp suất hơi thấp',
            'Cảm biến phản hồi chậm',
            'Đèn báo không sáng',
            'Điện áp không ổn định'
        ]
        
        sample_causes = [
            '',
            'Vòng bi bị mòn',
            'Hệ thống làm mát kém',
            'Bu lông lỏng',
            'Rò rỉ dầu nhỏ',
            'Dầu cũ, bẩn',
            'Bộ lọc tắc',
            'Kết nối lỏng',
            'Bóng đèn hỏng',
            'Điện áp nguồn không ổn'
        ]
        
        sample_countermeasures = [
            '',
            'Thay thế vòng bi mới',
            'Vệ sinh hệ thống làm mát',
            'Siết chặt bu lông',
            'Kiểm tra và sửa rò rỉ',
            'Thay dầu mới',
            'Vệ sinh bộ lọc',
            'Kiểm tra và kết nối lại',
            'Thay bóng đèn mới',
            'Kiểm tra nguồn điện'
        ]
        
        responsible_persons = ['Nguyễn Văn An', 'Trần Thị Bình', 'Lê Văn Cường', 'Phạm Thị Dung']
        
        for record in inspection_records:
            # Lấy tiêu chí phù hợp với thiết bị
            equipment = record.equipment
            applicable_criteria = []
            
            # Thêm global criteria
            global_criteria = models.InspectionCriteria.query.filter_by(is_global=True).all()
            applicable_criteria.extend(global_criteria)
            
            # Thêm specific criteria
            if equipment.machine_type:
                specific_criteria = equipment.machine_type.criteria.all()
                applicable_criteria.extend(specific_criteria)
            
            # Tạo kết quả cho một số tiêu chí ngẫu nhiên
            selected_criteria = random.sample(applicable_criteria, min(len(applicable_criteria), random.randint(3, 8)))
            
            for criteria in selected_criteria:
                result = models.InspectionResult()
                result.record_id = record.id
                result.criteria_id = criteria.id
                
                # 80% khả năng OK, 20% có vấn đề
                is_ok = random.random() < 0.8
                
                if is_ok:
                    result.actual_issue = ''
                    result.root_cause = ''
                    result.countermeasure = ''
                    result.responsible_person = ''
                    result.countermeasure_deadline = None
                    result.evaluation_before = True
                    result.evaluation_after = None
                else:
                    result.actual_issue = random.choice(sample_issues[1:])  # Bỏ empty
                    result.root_cause = random.choice(sample_causes[1:])
                    result.countermeasure = random.choice(sample_countermeasures[1:])
                    result.responsible_person = random.choice(responsible_persons)
                    result.countermeasure_deadline = date.today() + timedelta(days=random.randint(1, 14))
                    result.evaluation_before = False
                    result.evaluation_after = random.choice([True, False, None])
                
                db.session.add(result)
        
        print("Đã tạo kết quả kiểm tra mẫu")
        
        # Commit tất cả thay đổi
        db.session.commit()
        
        # In thống kê cuối
        print("\n" + "="*50)
        print("THỐNG KÊ DỮ LIỆU SAU KHI TẠO:")
        print("="*50)
        print(f"Department: {models.Department.query.count()} bản ghi")
        print(f"MachineType: {models.MachineType.query.count()} bản ghi")
        print(f"User: {models.User.query.count()} bản ghi")
        print(f"Equipment: {models.Equipment.query.count()} bản ghi")
        print(f"InspectionCriteria: {models.InspectionCriteria.query.count()} bản ghi")
        print(f"  - Global criteria: {models.InspectionCriteria.query.filter_by(is_global=True).count()}")
        print(f"  - Specific criteria: {models.InspectionCriteria.query.filter_by(is_global=False).count()}")
        print(f"InspectionRecord: {models.InspectionRecord.query.count()} bản ghi")
        print(f"InspectionResult: {models.InspectionResult.query.count()} bản ghi")
        print("\nĐã hoàn thành tạo dữ liệu mẫu toàn diện!")
        print("Mật khẩu mặc định:")
        print("- admin: admin123")
        print("- user khác: 123456")

if __name__ == '__main__':
    create_comprehensive_sample_data()
