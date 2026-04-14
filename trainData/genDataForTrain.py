import pandas as pd
import random

# Định nghĩa từ điển dữ liệu mở rộng
expanded_feedbacks = {
    'Battery_Heat': [
        "Máy nóng ran khi sạc, sụt pin nhanh sau khi up FOTA",
        "Pin tụt như tụt quần, để chờ qua đêm mất hơn 10%",
        "Cập nhật xong máy nóng hổi dù chỉ lướt Facebook",
        "On screen được có 3 tiếng là hết pin, bản cũ tốt hơn",
        "Sạc siêu nhanh giờ hiện sạc thường, máy rất nóng",
        "Sau khi cập nhật firmware, máy bị nóng nhanh khi sử dụng bình thường.",
        "Pin tụt nhanh và thiết bị nóng lên khi sạc.",
        "Thiết bị nóng bất thường khi mở 4G và dùng app nhẹ."
    ],
    'Network/Connectivity': [
        "Bắt wifi cực kỳ kém, hay bị rớt mạng liên tục",
        "Lên firmware mới xong bật 4G thi thoảng bị mất sóng",
        "Bluetooth kết nối tai nghe hay bị tịt 1 bên",
        "Không nhận sim 2 sau khi khởi động lại máy",
        "Kết nối WiFi không ổn định sau khi cập nhật firmware.",
        "4G thường xuyên bị mất tín hiệu khi di chuyển.",
        "Bluetooth không kết nối được với tai nghe.",
        "Máy không nhận sim trời ơi"
    ],
    'System/UI': [
        "Vuốt màn hình bị khựng, lag lòi mắt",
        "Bàn phím thỉnh thoảng gõ không ăn, đơ cảm ứng",
        "Nhiều lúc máy tự động sập nguồn khởi động lại",
        "Giao diện mới bị lỗi font chữ ở mục cài đặt",
        "Giao diện bị lag khi vuốt chuyển màn hình.",
        "Thanh thông báo hiển thị sai icon sau update.",
        "Máy bị treo khi mở đa nhiệm.",
        "Nhiều lúc vuốt màn hình bị lag không ăn"
    ],
    'Audio_Sound': [
        "Loa ngoài bị rè khi bật âm lượng trên 80%",
        "Mic lúc đàm thoại đầu dây bên kia nghe rất nhỏ",
        "Kết nối tai nghe Bluetooth hay bị ngắt quãng âm thanh",
        "Mất âm báo tin nhắn dù đã bật chế độ chuông",
        "Âm thanh loa ngoài bị rè khi mở to.",
        "Mic ghi âm không hoạt động ổn định.",
        "Âm lượng tự giảm khi xem video.",
        "Âm thanh bị méo tiếng khi xem Youtube"
    ],
    'S-Pen_Accessories': [
        "S Pen bị mất kết nối Air Action liên tục",
        "Viết bằng S Pen trên màn hình bị lệch tâm",
        "Cảm ứng đầu bút không nhạy sau khi update",
        "Rút bút ra nhưng máy không nhận diện được",
        "S-Pen không nhận diện khi viết.",
        "S-Pen bị trễ khi vẽ hoặc ghi chú.",
        "Không kết nối được S-Pen sau khi update.",
        "Bút viết bị đứt nét, không mượt như trước"
    ],
    'System_Apps': [
        "App Lịch (Calendar) không đồng bộ được sự kiện",
        "Ứng dụng Đồng hồ báo thức không kêu dù đã đặt giờ",
        "App Tin nhắn bị văng (crash) mỗi khi mở ảnh đính kèm",
        "Danh bạ load rất chậm, bấm gọi phải đợi 3 giây",
        "Ứng dụng hệ thống bị crash liên tục.",
        "App camera mặc định bị văng khi mở.",
        "Trình duyệt hệ thống load rất chậm.",
        "Trình gọi điện bị đơ khi có cuộc gọi chờ"
    ],
    'Performance_Lag': [
        "Vuốt thanh thông báo bị khựng (lag) cực kỳ khó chịu",
        "Chơi game Liên Quân bị drop FPS thảm hại",
        "Chuyển đổi giữa các app bị delay tầm 1 giây",
        "Máy hay bị treo (freeze) phải khởi động lại cứng",
        "Máy chạy chậm rõ rệt sau khi cập nhật.",
        "Chuyển app bị giật lag thường xuyên.",
        "Thời gian phản hồi lâu khi thao tác.",
        "Thao tác đa nhiệm không còn mượt như bản firmware cũ"
    ],
    'Ambiguous_General': [
        "Cập nhật xong thấy máy cứ lạ lạ, không ổn định",
        "Cảm giác bản build này làm máy chạy chán hẳn",
        "Nhiều lỗi lặt vặt quá, không biết tả sao cho hết",
        "Dùng cứ bị lỗi nhưng không rõ do app hay do hệ thống",
        "Máy hoạt động không ổn định sau update.",
        "Có nhiều lỗi nhỏ xuất hiện nhưng không rõ nguyên nhân.",
        "Trải nghiệm tổng thể kém hơn trước.",
        "Hối hận vì đã nhấn nút cập nhật, máy chạy quá tệ",
        "Sau khi cập nhật đã fix được các lỗi cũ, tuyệt vời",
        "Bản cập nhật này làm máy mượt hơn hẳn, rất đáng để lên"
    ],
    'Camera': [
        "Chụp đêm bị nhiễu hạt (noise) rất nặng",
        "Lấy nét tự động hoạt động sai, ảnh bị mờ",
        "App Camera bị đen màn hình khi chuyển sang góc rộng",
        "Camera bị mờ khi chụp ảnh.",
        "App camera bị lag khi quay video.",
        "Chất lượng ảnh giảm sau khi cập nhật.",
        "Màu sắc ảnh sau update nhìn rất ảo, không thật"
    ]
}

def generate_diverse_text(category, templates):
    # Thêm biến thể để tránh trùng lặp 100%
    text = random.choice(templates)
    suffixes = ["...", "!", " bực mình quá.", " quá tệ.", " thất vọng.", " cần fix gấp.", " giúp với."]
    prefixes = ["Mọi người ơi, ", "Ad xem lại, ", "Tình hình là ", "Sau khi up FOTA ", "Máy em "]
    
    if random.random() > 0.7:
        text = random.choice(prefixes) + text.lower()
    if random.random() > 0.7:
        text = text + random.choice(suffixes)
    return text

data = []
# Sinh 3000 dòng để đa dạng hơn
for i in range(3000):
    category = random.choice(list(expanded_feedbacks.keys()))
    raw_text = generate_diverse_text(category, expanded_feedbacks[category])
    
    data.append({
        'Feedback_ID': f"FB_{2000 + i}",
        'Review_Text': raw_text,
        'Bug_Category': category
    })

df = pd.DataFrame(data).sample(frac=1).reset_index(drop=True)
df.to_csv('trainData/User_Feedback_Advanced.csv', index=False, encoding='utf-8-sig')

print(f"Đã tạo {len(df)} dòng dữ liệu đa dạng!")
print(df['Bug_Category'].value_counts())