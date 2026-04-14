

#  Thư viện
- **Ngôn ngữ:** Python 3.x
- **Thư viện Machine Learning:** `scikit-learn` (Multinomial Naive Bayes, TF-IDF Vectorizer)
- **Xử lý dữ liệu:** `pandas`, `numpy`
- **Trực quan hóa:** `matplotlib`, `seaborn`, `tabulate`
- **Lưu trữ mô hình:** `joblib`

# Cấu trúc thư mục

Khai-pha-du-lieu/
│
├── train.py                          # Script huấn luyện mô hình và lưu file .pkl
├── demo.py                           # Script chạy thử nghiệm thực tế và Live Demo
├── User_Feedback_Advanced.csv        # Tập dữ liệu huấn luyện (3000 bản ghi)
├── User_Feedback_Test_Only.csv       # Tập dữ liệu kiểm thử độc lập (500 bản ghi)
├── tfidf_vectorizer.pkl              # File não bộ AI (Bộ từ vựng) - Tạo ra sau khi Train
├── naive_bayes_model.pkl             # File não bộ AI (Mô hình) - Tạo ra sau khi Train
├── confusion_matrix.png              # Ảnh xuất ra: Ma trận nhầm lẫn
├── performance_table.png             # Ảnh xuất ra: Bảng hiệu suất chi tiết
└── README.md                         # Tài liệu dự án
