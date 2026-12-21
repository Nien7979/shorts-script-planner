# Shorts Script Planner

Công cụ lập kế hoạch kịch bản video ngắn tiếng Việt (18–25 giây) — viết gốc bằng Python, chỉ dùng thư viện chuẩn.

## Tính năng
- **Ước lượng thời lượng thoại** theo tốc độ đọc tiếng Việt (~2,6 từ/giây).
- **Chấm hook 0–2 giây** (thang 10): độ ngắn, yếu tố xung đột/bất ngờ, dấu câu cảm xúc — kèm lý do.
- **Sinh phụ đề SRT** tự chia thời gian theo từng dòng thoại.
- **QC thang 100, ngưỡng đăng ≥95**, có lỗi phủ quyết: bản quyền chưa sạch, title card tĩnh.
- **plan_script()**: gộp hook + thoại thành kế hoạch hoàn chỉnh kèm SRT.

## Ví dụ
```python
from src.planner import plan_script, qc_score

ke_hoach = plan_script(
    "Con muốn trả lại quà!",
    ["Con chỉ muốn Ba nghỉ một ngày", "Cả nhà mình chơi với nhau thôi"],
)
print(ke_hoach["hook"], ke_hoach["thoi_luong_uoc_tinh_s"])
print(ke_hoach["srt"])
```

## Kiểm thử
```bash
python3 -m unittest discover -s tests -v
```

## Giấy phép
MIT — xem file LICENSE.

## Tải ứng dụng (Windows / macOS / Android / iOS)
- **Windows**: file `shorts-script-planner-windows.exe` trong [Releases](https://github.com/Nien7979/shorts-script-planner/releases) — chạy trực tiếp.
- **macOS** (Apple Silicon): `shorts-script-planner-macos.zip` trong Releases — giải nén, chuột phải app → Mở lần đầu.
- **Android**: `shorts-script-planner-android.apk` trong Releases — cài trực tiếp.
- **iOS/iPhone**: mở https://nien7979.github.io/shorts-script-planner/ bằng Safari → Chia sẻ → **Thêm vào Màn hình chính** (PWA chạy offline). Không có IPA cài trực tiếp vì Apple yêu cầu ký bằng tài khoản Apple Developer trả phí.
- Chạy từ mã nguồn: `python3 app.py` (GUI) hoặc xem thư mục `web/` (PWA).
