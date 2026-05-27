# 📚 English Learning Game

Một ứng dụng học tiếng Anh interactiveication được phát triển bằng **Python** với giao diện **Tkinter**.

## 👨‍💻 Người Phát Triển
- **Dương Đăng Sơn** (Dương Đăng Sơn)

## 🎯 Mục Đích
Giúp người học tiếng Anh luyện tập từ vựng và ngữ pháp thông qua hai chế độ học tập khác nhau.

---

## ✨ Tính Năng Chính

### 🎮 Quiz Mode (Chế Độ Trắc Nghiệm)
- **Trả lời câu hỏi** để kiếm điểm
- **Hệ thống gợi ý thông minh** (2 gợi ý/câu):
  - Gợi ý 1️⃣: Hiển thị độ dài của đáp án
  - Gợi ý 2️⃣: Hiển thị chữ cái đầu và cuối (ví dụ: `g**`)
- **Skip câu hỏi**: Bỏ qua câu khó
- **Xem định nghĩa**: Giải thích tiếng Anh-Việt
- **Thống kê điểm số**: Xem điểm cuối cùng và phần trăm
- **Feedback động**: Nhận xét dựa trên kết quả (Tuyệt vời, Rất tốt, Khá tốt...)

### 📚 Learning Mode (Chế Độ Học Tập)
- **Xem tất cả câu hỏi** từ đầu đến cuối
- **Hiển thị đáp án trực tiếp** - không cần trả lời
- **Giải thích chi tiết** - định nghĩa tiếng Anh-Việt cho từng câu
- **Điều hướng dễ dàng** - nút Previous/Next
- **Không có áp lực điểm số** - chỉ để học tập

### 💡 Tính Năng Khác
- **Menu chính** - dễ dàng chọn chế độ chơi
- **Giao diện đẹp** - màu sắc bắt mắt, font chữ rõ ràng
- **Phím tắt** - Nhấn Enter để submit câu trả lời
- **Thanh tiến độ** - Theo dõi vị trí hiện tại (Question X/30)
- **Shuffle câu hỏi** - Quiz Mode sắp xếp ngẫu nhiên câu hỏi

---

## 🚀 Cách Sử Dụng

### Cài Đặt
1. **Clone repository:**
   ```bash
   git clone https://github.com/sonviplm1-ops/trac-nghiem-python.git
   cd trac-nghiem-python
   ```

2. **Chạy ứng dụng:**
   ```bash
   python main.py
   ```

### Yêu Cầu
- **Python 3.x** trở lên
- **Tkinter** (thường được cài sẵn với Python)
- File `questions.json` phải nằm cùng thư mục với `main.py`

### Quy Trình Sử Dụng
1. **Chạy chương trình** → Hiển thị **Menu Chính**
2. **Chọn chế độ:**
   - 🎮 **Quiz Mode** - Làm bài trắc nghiệm
   - 📚 **Learning Mode** - Học tập
3. **Quiz Mode:**
   - Đọc câu hỏi
   - Nhập đáp án → Nhấn **Submit** hoặc **Enter**
   - Sử dụng **Hint**, **Skip**, **Definition** nếu cần
   - Xem kết quả cuối cùng
4. **Learning Mode:**
   - Đọc câu hỏi và đáp án
   - Xem định nghĩa
   - Duyệt qua các câu bằng **Previous/Next**

---

## 📁 Cấu Trúc File

```
trac-nghiem-python/
├── main.py              # File chính của ứng dụng
├── questions.json       # Dữ liệu câu hỏi (30 câu)
└── README.md           # File hướng dẫn này
```

---

## 📊 Dữ Liệu Câu Hỏi

**File `questions.json` chứa:**
- 30 câu hỏi tiếng Anh
- **Mức độ:** Sơ cấp - Trung cấp
- **Chủ đề:** Ngữ pháp cơ bản, từ vựng hàng ngày
- **Định dạng mỗi câu:**
  ```json
  {
    "sentence": "I ___ to school every day.",
    "answer": "go",
    "definition": "go (đi) - di chuyển từ nơi này đến nơi khác"
  }
  ```

### Danh Sách Câu Hỏi
1. I ___ to school every day. → `go`
2. She ___ TV now. → `is watching`
3. They ___ football on Sunday. → `play`
4. This is my ___ book. → `favorite`
5. He ___ up at 6 a.m. → `gets`
... và 25 câu khác

---

## 🎨 Giao Diện & Thiết Kế

### Màu Sắc
- 🟢 **Quiz Mode**: Xanh lá (#4CAF50)
- 🔵 **Learning Mode**: Xanh dương (#2196F3)
- 🟡 **Skip**: Cam (#FF9800)
- 🟣 **Definition**: Tím (#9C27B0)

### Nút Điều Khiển
| Nút | Chế Độ | Chức Năng |
|-----|--------|----------|
| Submit | Quiz | Kiểm tra đáp án |
| Hint (0/2) | Quiz | Xem gợi ý |
| Skip | Quiz | Bỏ qua câu |
| Definition | Quiz | Xem định nghĩa |
| Previous/Next | Learn | Điều hướng câu |
| Back | Cả hai | Quay lại menu |

---

## 💻 Công Nghệ Sử Dụng
- **Ngôn Ngữ:** Python 3
- **GUI Framework:** Tkinter
- **Định Dạng Dữ Liệu:** JSON
- **Hệ Điều Hành:** Windows, macOS, Linux

---

## 📝 Ví Dụ Sử Dụng

### Quiz Mode:
```
Câu hỏi: "I ___ to school every day."
Bạn nhập: "go"
Kết quả: ✓ Correct! (Điểm +1)
```

### Learning Mode:
```
Câu hỏi: "She ___ TV now."
Đáp án: is watching
Định nghĩa: is watching (đang xem) - hiện tại đang thực hiện hành động
```

---

## 🔄 Phát Triển Trong Tương Lai
- [ ] Thêm nhiều câu hỏi hơn (100+)
- [ ] Phân loại câu hỏi theo chủ đề (Grammar, Vocabulary...)
- [ ] Lưu điểm số vào file
- [ ] Thống kê tiến bộ học tập
- [ ] Phát âm tiếng Anh (Text-to-Speech)
- [ ] Chế độ chơi đa người
- [ ] Bảng xếp hạng cao điểm

---

## 🐛 Báo Cáo Lỗi
Nếu gặp vấn đề, vui lòng kiểm tra:
1. Python 3.x đã cài đặt?
2. Tkinter đã cài đặt?
3. File `questions.json` có tồn tại?
4. File `questions.json` có hợp lệ (JSON format)?

---

## 📄 Giấy Phép
Dự án này được phát triển cho mục đích học tập.

---

## 📧 Liên Hệ
- **Tác Giả:** Dương Đăng Sơn
- **GitHub:** [@sonviplm1-ops](https://github.com/sonviplm1-ops)
- **Repository:** [trac-nghiem-python](https://github.com/sonviplm1-ops/trac-nghiem-python)

---

**Chúc bạn học tập vui vẻ! 🚀📚**
