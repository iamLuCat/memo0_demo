# 🧠 Personalized AI Assistant (with Mem0 & Qdrant)

Một trợ lý ảo AI có khả năng "nhớ" thông tin người dùng nhờ vào `Mem0` và cơ sở dữ liệu vector `Qdrant`.

## 🛠 Yêu cầu hệ thống

1.  **Python** (3.10 trở lên)
2.  **Docker Desktop** (Để chạy Qdrant)
3.  **OpenAI API Key**

## 🚀 Cài đặt (Từ A-Z)

### Bước 1: Chuẩn bị môi trường

Tạo môi trường ảo và cài đặt thư viện:

```bash
# Tạo virtual environment
python3 -m venv .venv

# Kích hoạt môi trường (Mac/Linux)
source .venv/bin/activate
# Hoặc Windows: .venv\Scripts\activate

# Cài đặt thư viện
pip install -r requirements.txt
```

Nếu chưa có file `requirements.txt`, cài thủ công:
```bash
pip install openai mem0ai qdrant-client
```

### Bước 2: Cài đặt & Chạy Qdrant (Database)

Chúng ta sử dụng Docker để chạy Qdrant. Dữ liệu sẽ được lưu vào một **Docker Volume** để đảm bảo bền vững (không bị mất khi tắt container).

Chạy lệnh sau:

```bash
docker run -p 6333:6333 \
    -v qdrant_data:/qdrant/storage \
    --name qdrant_mem0 \
    --restart unless-stopped \
    -d qdrant/qdrant
```

*   `qdrant_data`: Tên volume chứa dữ liệu.
*   `--restart unless-stopped`: Tự động chạy lại khi khởi động máy.

### Bước 3: Cấu hình API Key

Bạn cần đặt OpenAI API Key vào biến môi trường hoặc sửa trực tiếp trong file (không khuyến khích hardcode).

**Cách tốt nhất (MacOS/Linux):**
```bash
export OPENAI_API_KEY="sk-..."
```

Hoặc tạo file `.env` (cần cài thêm `python-dotenv` để load nếu muốn).

---

## 🏃 Chạy ứng dụng

### 1. Ứng dụng Chat (Console)

```bash
python app.py
```
*   Nhập **User ID** để bắt đầu.
*   Lệnh trong app:
    *   `info`: Xem ký ức hiện tại của user.
    *   `logout`: Đổi user.
    *   `exit`: Thoát.

### 2. Ứng dụng AI Web Interface (RECOMMENDED)

Giao diện chat trực quan trên trình duyệt (đẹp hơn console):

```bash
# Sẽ chạy server tại http://localhost:5001
export OPENAI_API_KEY="sk-..." # Nếu chưa có
python server.py
```

*   Truy cập: [http://localhost:5001](http://localhost:5001)

### 3. Giả lập hội thoại (Test)

Để nạp nhanh dữ liệu mẫu vào bộ nhớ:

```bash
python simulate_conversation.py
```

---

## 🧐 Kiểm tra dữ liệu (Qdrant Dashboard)

Truy cập trình duyệt: [http://localhost:6333/dashboard](http://localhost:6333/dashboard)

*   Bạn sẽ thấy collections `mem0` chứa các vector ký ức.

## 🧹 Quản lý Docker

*   **Dừng Qdrant**: `docker stop qdrant_mem0`
*   **Bật lại**: `docker start qdrant_mem0`
*   **Xóa toàn bộ dữ liệu** (Cẩn thận!):
    ```bash
    docker stop qdrant_mem0
    docker rm qdrant_mem0
    docker volume rm qdrant_data
    ```
