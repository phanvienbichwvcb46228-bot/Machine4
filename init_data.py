#!/usr/bin/env python3
"""
Script để khởi tạo dữ liệu mẫu cho hệ thống kiểm tra bảo dưỡng
"""

from main import app
from database import db
import models

def init_sample_data():
    """Khởi tạo dữ liệu mẫu"""
    with app.app_context():
        # Tạo bảng nếu chưa có
        db.create_all()
        
        # Kiểm tra xem đã có dữ liệu chưa
        if models.Equipment.query.first():
            print("Dữ liệu đã tồn tại, bỏ qua việc khởi tạo")
            return
        
        print("Đang khởi tạo dữ liệu mẫu...")
        
        # Tạo thiết bị mẫu
        equipment1 = models.Equipment()
        equipment1.name = "Máy Nén Khí Atlas Copco GA30"
        equipment1.code = "AC-GA30-001"
        equipment1.description = "Máy nén khí trục vít dung tích 30HP"
        equipment1.location = "Xưởng sản xuất A"
        
        equipment2 = models.Equipment()
        equipment2.name = "Máy Tiện CNC Fanuc 21i"
        equipment2.code = "CNC-F21-002"
        equipment2.description = "Máy tiện CNC điều khiển số Fanuc"
        equipment2.location = "Xưởng gia công B"
        
        equipment3 = models.Equipment()
        equipment3.name = "Máy Phay Universal X6325"
        equipment3.code = "UNI-X6325-003"
        equipment3.description = "Máy phay vạn năng X6325"
        equipment3.location = "Xưởng cơ khí C"
        
        equipments = [equipment1, equipment2, equipment3]
        
        for equipment in equipments:
            db.session.add(equipment)
        
        # Tạo tiêu chí đánh giá (global criteria áp dụng cho tất cả thiết bị)
        criteria_data = [
            {
                'name': 'Kiểm tra độ rung động cơ',
                'standard': 'Độ rung không vượt quá 3.5mm/s theo tiêu chuẩn ISO 10816',
                'method': 'Sử dụng máy đo độ rung tại 4 điểm: đầu và cuối động cơ, theo phương ngang và dọc',
                'order': 1
            },
            {
                'name': 'Kiểm tra nhiệt độ động cơ',
                'standard': 'Nhiệt độ vỏ động cơ không vượt quá 80°C',
                'method': 'Đo bằng súng nhiệt kế hồng ngoại tại các điểm bearing và thân động cơ',
                'order': 2
            },
            {
                'name': 'Kiểm tra tiếng ồn bất thường',
                'standard': 'Không có tiếng ồn bất thường, tiếng kêu lạ',
                'method': 'Nghe bằng tai và sử dụng ống nghe cơ khí',
                'order': 3
            },
            {
                'name': 'Kiểm tra mức dầu bôi trơn',
                'standard': 'Mức dầu trong khoảng MIN-MAX trên thước đo',
                'method': 'Quan sát thước đo dầu khi máy dừng ít nhất 15 phút',
                'order': 4
            },
            {
                'name': 'Kiểm tra chất lượng dầu',
                'standard': 'Dầu trong, không có cặn bẩn, không có nước',
                'method': 'Quan sát màu sắc, độ trong và lấy mẫu kiểm tra',
                'order': 5
            },
            {
                'name': 'Kiểm tra hệ thống tuần hoàn dầu',
                'standard': 'Áp suất dầu 2-4 bar, không rò rỉ',
                'method': 'Đọc đồng hồ áp suất và kiểm tra rò rỉ tại các điểm nối',
                'order': 6
            },
            {
                'name': 'Kiểm tra nút dừng khẩn cấp',
                'standard': 'Nút Emergency Stop hoạt động bình thường',
                'method': 'Nhấn nút và kiểm tra máy dừng ngay lập tức',
                'order': 7
            },
            {
                'name': 'Kiểm tra cảm biến an toàn',
                'standard': 'Tất cả cảm biến hoạt động đúng chức năng',
                'method': 'Test từng cảm biến và kiểm tra tín hiệu phản hồi',
                'order': 8
            },
            {
                'name': 'Kiểm tra hệ thống báo động',
                'standard': 'Còi báo và đèn báo hoạt động bình thường',
                'method': 'Kích hoạt thử nghiệm hệ thống báo động',
                'order': 9
            },
            {
                'name': 'Kiểm tra điện áp vào',
                'standard': 'Điện áp 380V ±5%, cân bằng 3 pha',
                'method': 'Đo bằng đồng hồ vạn năng tại tủ điện chính',
                'order': 10
            },
            {
                'name': 'Kiểm tra dòng điện tiêu thụ',
                'standard': 'Dòng điện trong giới hạn định mức, không quá tải',
                'method': 'Đo dòng điện bằng ampe kìm tại từng pha',
                'order': 11
            },
            {
                'name': 'Kiểm tra hệ thống tiếp địa',
                'standard': 'Điện trở tiếp địa < 4 Ohm',
                'method': 'Đo bằng máy đo điện trở tiếp địa',
                'order': 12
            }
        ]
        
        # Thêm các tiêu chí vào database (tất cả là global criteria)
        for criteria_info in criteria_data:
            criteria = models.InspectionCriteria()
            criteria.name = criteria_info['name']
            criteria.evaluation_standard = criteria_info['standard']
            criteria.evaluation_method = criteria_info['method']
            criteria.order = criteria_info['order']
            criteria.is_global = True
            db.session.add(criteria)
        
        db.session.commit()
        print("Đã khởi tạo dữ liệu mẫu thành công!")
        print(f"- {len(equipments)} thiết bị")
        print(f"- {len(criteria_data)} tiêu chí đánh giá")

if __name__ == '__main__':
    init_sample_data()