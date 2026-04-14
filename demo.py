import pandas as pd
import joblib
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import seaborn as sns
import matplotlib.pyplot as plt

# 1. ĐỌC DỮ LIỆU VÀ TẢI MÔ HÌNH
print("Đang tải dữ liệu test và mô hình AI...")
try:
    # LƯU Ý: Điều chỉnh đường dẫn đến file CSV của bạn nếu cần
    df_test = pd.read_csv('demoData/User_Feedback_Test_Only.csv') 
    
    # Tải bộ vectorizer TF-IDF và mô hình Naive Bayes đã lưu
    tfidf = joblib.load('models/tfidf_vectorizer.pkl')
    model = joblib.load('models/naive_bayes_model.pkl')
    print("Tải dữ liệu và mô hình thành công!\n")
except FileNotFoundError as e:
    print(f"Lỗi: Không tìm thấy file. Vui lòng kiểm tra lại đường dẫn. Chi tiết lỗi: {e}")
    exit()

# Tách văn bản và nhãn thực tế
X_test = df_test['Review_Text']
y_test_actual = df_test['Bug_Category']

# 2. ĐƯA RA DỰ ĐOÁN
print("Đang đưa ra dự đoán trên tập test độc lập...")
# Biến đổi văn bản sang dạng số (TF-IDF)
X_test_tfidf = tfidf.transform(X_test)
# Mô hình dự đoán nhãn
y_pred = model.predict(X_test_tfidf)

# 3. TẠO VÀ LƯU MA TRẬN NHẦM LẪN THÀNH FILE PNG
print("Đang vẽ ma trận nhầm lẫn và lưu thành file PNG...")
# Tính toán ma trận nhầm lẫn
cm = confusion_matrix(y_test_actual, y_pred, labels=model.classes_)

# Khởi tạo cửa sổ hình ảnh với kích thước phù hợp cho ma trận nhầm lẫn
plt.figure(figsize=(10, 8))

# Sử dụng seaborn heatmap để vẽ ma trận nhầm lẫn
sns.heatmap(cm, annot=True, fmt='d', cmap='Oranges', 
            xticklabels=model.classes_, yticklabels=model.classes_)

# Thêm tiêu đề và nhãn cho các trục
plt.title('Ma trận nhầm lẫn - Đánh giá trên tập dữ liệu mới')
plt.ylabel('Nhãn thực tế (Actual Label)')
plt.xlabel('Nhãn dự đoán (Predicted Label)')

# Tự động căn chỉnh bố cục để không bị mất chữ
plt.tight_layout()

# Lưu ma trận nhầm lẫn thành file PNG
conf_matrix_filename = 'confusion_matrix.png'
plt.savefig(conf_matrix_filename, dpi=300)
plt.close() # Đóng cửa sổ hình ảnh để không hiển thị lên màn hình
print(f"Đã lưu ma trận nhầm lẫn thành file '{conf_matrix_filename}'")


# 4. TẠO VÀ LƯU BẢNG HIỆU SUẤT CHI TIẾT THÀNH FILE PNG
print("Đang tạo bảng hiệu suất chi tiết và lưu thành file PNG...")
# Chuyển classification_report thành dạng bảng (DataFrame)
report_dict = classification_report(y_test_actual, y_pred, output_dict=True)
df_report = pd.DataFrame(report_dict).transpose()

# Loại bỏ các dòng thống kê thừa ở cuối để bảng gọn gàng hơn
df_report = df_report.drop(['accuracy', 'macro avg', 'weighted avg'], errors='ignore')

# Đổi tên cột sang tiếng Việt cho báo cáo
df_report.columns = ['Độ chính xác (Precision)', 'Độ bao phủ (Recall)', 'Điểm F1-Score', 'Số lượng mẫu']

# Làm tròn số thập phân
df_report = df_report.round(2)
df_report['Số lượng mẫu'] = df_report['Số lượng mẫu'].astype(int)

# Khởi tạo cửa sổ hình ảnh với kích thước phù hợp cho bảng hiệu suất chi tiết
fig, ax = plt.subplots(figsize=(12, 6))

# Tắt hiển thị các trục
ax.axis('off')

# Tạo bảng tĩnh từ DataFrame
table = ax.table(cellText=df_report.values,
                 colLabels=df_report.columns,
                 rowLabels=df_report.index,
                 cellLoc='center',
                 loc='center')

# Định dạng bảng
table.set_fontsize(14)
table.scale(1, 2) # Tăng chiều cao của các ô

# Thêm tiêu đề cho bảng hiệu suất chi tiết
ax.set_title('Bảng hiệu suất chi tiết - Đánh giá trên tập dữ liệu mới', fontsize=18)

# Tự động căn chỉnh bố cục để không bị mất chữ
plt.tight_layout()

# Lưu bảng hiệu suất chi tiết thành file PNG
perf_table_filename = 'performance_table.png'
plt.savefig(perf_table_filename, dpi=300)
plt.close() # Đóng cửa sổ hình ảnh để không hiển thị lên màn hình
print(f"Đã lưu bảng hiệu suất chi tiết thành file '{perf_table_filename}'")


# 5. XUẤT FILE KẾT QUẢ ĐỐI CHIẾU (Dành cho Demo)
# Phần này giữ nguyên như trong code demo trước
df_test['Dự đoán của AI'] = y_pred
demo_result_filename = 'Ket_Qua_Doi_Chieu_FOTA.csv'
df_test.to_csv(demo_result_filename, index=False, encoding='utf-8-sig')
print(f"\nĐã phân loại xong file Test! Kết quả được lưu tại '{demo_result_filename}'\n")

# 6. CHẾ ĐỘ NHẬP TAY (LIVE DEMO)
# Phần này giữ nguyên như trong code demo trước
print("--- CHẾ ĐỘ LIVE DEMO (THỬ NGHIỆM THỰC TẾ) ---")
print("Gõ 'exit' để thoát chương trình.")

while True:
    user_input = input(">> Nhập câu phàn nàn của khách hàng: ")
    if user_input.lower() == 'exit':
        break
        
    if user_input.strip() == "":
        continue
        
    # AI xử lý câu nhập vào
    input_tfidf = tfidf.transform([user_input])
    prediction = model.predict(input_tfidf)[0]
    
    print(f"   => AI phân loại lỗi này thuộc nhóm: [{prediction}]\n")