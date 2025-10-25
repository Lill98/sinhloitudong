# Website Chúc Tết

Đây là một ứng dụng web đơn giản để tạo lời chúc Tết.

## Cấu trúc dự án

- `backend/`: Chứa backend Flask.
  - `app.py`: Ứng dụng Flask chính.
  - `requirements.txt`: Các gói Python cần thiết.
- `frontend/`: Chứa HTML, CSS, và JavaScript cho giao diện.
- `data/`: Chứa logo của Techcombank (`logo.jpg`).
- `Procfile`: Chỉ định lệnh để Railway chạy ứng dụng.

## Chạy ứng dụng tại máy cá nhân (Locally)

1. **Cài đặt các gói cần thiết:**
   ```bash
   pip install -r backend/requirements.txt
   ```

2. **Chạy backend:**
   ```bash
   python backend/app.py
   ```
   Ứng dụng sẽ chạy tại `http://127.0.0.1:5000`.

3. **Mở giao diện:**
   Mở trình duyệt và truy cập `http://127.0.0.1:5000`.

## Hướng dẫn triển khai trên Railway

Để triển khai ứng dụng này lên Railway, bạn cần làm theo các bước sau.

### Bước 1: Chuẩn bị mã nguồn trên GitHub

1.  **Tạo một repository mới trên GitHub.**
2.  **Đẩy toàn bộ mã nguồn của dự án này lên repository đó.**
    *   Hãy chắc chắn rằng bạn đã thay thế file `data/logo.jpg` bằng logo thật của Techcombank.

### Bước 2: Tạo dự án trên Railway

1.  **Đăng nhập vào tài khoản Railway của bạn.**
2.  Nhấn vào nút **"New Project"**.
3.  Chọn **"Deploy from GitHub repo"** và chọn repository bạn vừa tạo ở Bước 1.

### Bước 3: Cấu hình và triển khai

1.  **Railway sẽ tự động phát hiện `Procfile` của bạn.** Nó sẽ sử dụng lệnh trong `Procfile` để chạy ứng dụng của bạn. Lệnh đó là:
    ```
    web: gunicorn backend.app:app
    ```
2.  **Railway cũng sẽ tự động cài đặt các gói trong `backend/requirements.txt`** trước khi chạy ứng dụng.
3.  Sau khi quá trình build và deploy hoàn tất, Railway sẽ cung cấp cho bạn một đường link công khai (ví dụ: `your-project-name.up.railway.app`). Bạn có thể truy cập vào đường link đó để xem ứng dụng của mình.

### Lưu ý quan trọng

*   **Logo:** Hãy chắc chắn rằng bạn đã đặt logo đúng tên `logo.jpg` vào thư mục `data`.
*   **Biến môi trường:** Ứng dụng này được thiết lập để sử dụng biến môi trường `PORT` mà Railway cung cấp. Bạn không cần cấu hình gì thêm về port.

Chúc bạn thành công!
