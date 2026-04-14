import pandas as pd
import random

# Định nghĩa các mẫu câu MỚI cho file Test (khác với file Train)
test_templates = {
    'Battery_Heat': ["Máy nóng khi đang sạc", "Sụt 20% pin chỉ trong 1 tiếng xem video", "Nhiệt độ báo quá cao phải dừng sạc"],
    'Network/Connectivity': ["Sóng 4G chán quá, lúc hiện lúc mất", "Không thể kết nối với wifi ở nhà dù đã reset", "Sim 1 báo không có dịch vụ"],
    'System/UI': ["Màn hình khóa bị đơ không mở được", "Giao diện One UI mới này giật quá", "Lỗi font chữ tiếng Việt ở thanh thông báo"],
    'Audio_Sound': ["Loa thoại nghe bị rè rè rất khó chịu", "Cắm tai nghe vào máy không nhận diện được", "Mất tiếng hoàn toàn khi chơi game"],
    'S-Pen_Accessories': ["Bút S Pen không sạc được pin", "Viết trên màn hình bị chậm (delay)", "Nút bấm trên bút không hoạt động"],
    'System_Apps': ["Vào app Tin nhắn là bị văng ra", "Đồng hồ không báo thức đúng giờ", "Danh bạ bị trắng xóa không hiện tên"],
    'Performance_Lag': ["Mở app camera mất tận 5 giây", "Máy chạy chậm chạp như rùa bò", "Tại sao máy ở màn hình khởi động lâu thế?", "Đang dùng thì máy tự khởi động lại"],
    'Ambiguous_General': [ "Pin trâu, máy mát, rất đáng để lên","Bản build này quá nhiều lỗi vặt", "Samsung nên xem lại bản cập nhật này", "Dùng cực kỳ ức chế sau khi up firmware"],
    'Camera': ["Ảnh chụp bị nhòe dù tay không rung", "Quay video bị giật hình liên tục", "Camera góc rộng bị lỗi màu sắc"],
}

data_test = []
for i in range(500): # Tạo 500 dòng test
    category = random.choice(list(test_templates.keys()))
    text = random.choice(test_templates[category])
    
    # Thêm nhiễu nhẹ
    if random.random() > 0.5: text = "Up xong là " + text.lower()
    
    data_test.append({
        'Feedback_ID': f"FB_TEST_{5000 + i}",
        'Review_Text': text,
        'Bug_Category': category
    })

df_test = pd.DataFrame(data_test)
df_test.to_csv('demoData/User_Feedback_Test_Only.csv', index=False, encoding='utf-8-sig')
print("Đã tạo file Test riêng biệt với 500 dòng!")