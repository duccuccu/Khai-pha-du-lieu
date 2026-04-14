import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt
import joblib  # Thư viện dùng để lưu mô hình

print("Đang đọc dữ liệu và huấn luyện mô hình...")

# 1. Đọc dữ liệu Train
df = pd.read_csv('trainData/User_Feedback_Advanced.csv')

# 2. Chia dữ liệu (80% học, 20% thi nội bộ)
X_train, X_test, y_train, y_test = train_test_split(
    df['Review_Text'], df['Bug_Category'], test_size=0.2, random_state=42
)

# 3. Tiền xử lý TF-IDF
tfidf = TfidfVectorizer(max_features=2500)
X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

# 4. Huấn luyện Naive Bayes
model = MultinomialNB()
model.fit(X_train_tfidf, y_train)

# 5. Đánh giá nhanh
y_pred = model.predict(X_test_tfidf)
print(f"Độ chính xác nội bộ (Accuracy): {accuracy_score(y_test, y_pred)*100:.2f}%")

# 6. LƯU MÔ HÌNH (Đây là bước quan trọng nhất)
# Lưu bộ vectorizer và model thành 2 file .pkl
joblib.dump(tfidf, 'models/tfidf_vectorizer.pkl')
joblib.dump(model, 'models/naive_bayes_model.pkl')
print("Đã lưu thành công AI vào file 'models/tfidf_vectorizer.pkl' và 'models/naive_bayes_model.pkl'")

# 7. Vẽ ma trận (Tùy chọn cho báo cáo)
plt.figure(figsize=(10, 6))
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=model.classes_, yticklabels=model.classes_)
plt.title('Ma trận nhầm lẫn - Tập Train')
plt.tight_layout()
plt.show()