# FBP Study Reminder — Hướng dẫn setup

Gửi nhắc học vào Telegram mỗi giờ từ 8h–17h, hoàn toàn miễn phí, không cần server.

---

## Bước 1 — Tạo Telegram Bot (5 phút)

1. Mở Telegram, tìm **@BotFather**
2. Gõ `/newbot`
3. Đặt tên bot (VD: `FBP Coach`) và username (VD: `fbp_coach_tam_bot`)
4. BotFather sẽ trả về **Bot Token** — dạng `123456789:ABCdef...`
   → Copy lại, dùng ở Bước 3

5. Tìm bot vừa tạo trong Telegram, bấm **Start** (quan trọng!)

---

## Bước 2 — Lấy Chat ID của bạn (2 phút)

1. Tìm **@userinfobot** trên Telegram
2. Gõ `/start`
3. Bot sẽ trả về **Id:** `123456789` — đó là Chat ID của bạn
   → Copy lại

---

## Bước 3 — Tạo GitHub repo (5 phút)

1. Vào https://github.com/new
2. Tên repo: `fbp-reminder` (private hoặc public đều được)
3. Tạo xong, upload 2 file:
   - `send_reminder.py` (vào thư mục gốc)
   - `.github/workflows/reminder.yml` (tạo đúng cấu trúc thư mục)

   Cách nhanh: dùng GitHub Desktop hoặc kéo thả file lên web UI

---

## Bước 4 — Thêm Secrets vào GitHub (3 phút)

1. Vào repo → **Settings** → **Secrets and variables** → **Actions**
2. Bấm **New repository secret**, thêm 2 secret:

   | Name | Value |
   |------|-------|
   | `TELEGRAM_BOT_TOKEN` | Token từ BotFather (Bước 1) |
   | `TELEGRAM_CHAT_ID` | Chat ID của bạn (Bước 2) |

---

## Bước 5 — Test thử (1 phút)

1. Vào repo → tab **Actions**
2. Chọn workflow **FBP Study Reminder**
3. Bấm **Run workflow** → **Run workflow**
4. Chờ ~30 giây → kiểm tra Telegram

Nếu nhận được tin nhắn = thành công! 🎉

---

## Lịch nhắc

| Giờ VN | Nội dung |
|--------|----------|
| 8h  | Prompt buổi sáng |
| 9h  | Prompt thứ 2 |
| 10h | Prompt thứ 3 |
| 11h | Prompt thứ 4 |
| 12h–17h | Tiếp tục theo slot |

Nội dung thay đổi theo **ngày trong tuần** (Thứ 2 = N1, Thứ 3 = N2, ..., Chủ nhật = N7).

---

## Lưu ý

- GitHub Actions free tier: 2,000 phút/tháng. Bot này dùng ~10 phút/tháng — hoàn toàn trong giới hạn.
- Nếu GitHub Actions bị delay vài phút là bình thường (server bận).
- Để tắt tạm: vào Actions → disable workflow.
