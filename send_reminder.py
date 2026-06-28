import os
import random
import requests
from datetime import datetime

# ── Config từ GitHub Secrets ──
BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID   = os.environ["TELEGRAM_CHAT_ID"]

# ── Nội dung nhắc theo ngày trong tuần ──
TOPICS = [
    {
        "day": "N1", "title": "Ngôn ngữ FBP",
        "prompts": [
            "📊 Variance analysis là gì? Thử giải thích trong 2 câu.",
            "📊 Budget vs Forecast — bạn phân biệt được chưa? Nhớ lại 1 điểm khác biệt chính.",
            "📊 KPI nào gắn trực tiếp với kinh nghiệm AR của bạn? (Gợi ý: DSO)",
            "📊 Thử mô tả 1 tình huống AR của bạn bằng ngôn ngữ FBP: insight + đề xuất.",
        ],
    },
    {
        "day": "N2", "title": "Excel thực chiến",
        "prompts": [
            "📗 Viết (nhẩm) công thức INDEX/MATCH để tra tên khách hàng theo mã.",
            "📗 SUMIFS: tính tổng AR của KH A trong tháng 6 — bạn viết được không?",
            "📗 Mô tả 3 bước tạo AR Aging Report bằng PivotTable.",
            "📗 Budget 100, Actual 85 → Variance % là bao nhiêu? Diễn đạt cho manager nghe.",
        ],
    },
    {
        "day": "N3", "title": "Business acumen",
        "prompts": [
            "💼 P&L có những dòng chính nào? Thử liệt kê theo thứ tự từ trên xuống.",
            "💼 Gross margin giảm — kể 3 nguyên nhân có thể xảy ra.",
            "💼 Promotional ROI = ? Thử nhớ lại công thức và 1 ví dụ số.",
            "💼 Bạn sẽ hỏi ngược nhà tuyển dụng câu gì? Thử nghĩ 1 câu thông minh.",
        ],
    },
    {
        "day": "N4", "title": "Câu chuyện cá nhân",
        "prompts": [
            "🙋 Thử tự giới thiệu bản thân trong 90 giây — nhẩm trong đầu.",
            "🙋 Tại sao bạn chuyển từ AR sang FBP? Trả lời không dùng từ 'thử thách mới'.",
            "🙋 Điểm mạnh độc đáo nhất của bạn so với ứng viên cùng level là gì?",
            "🙋 Điểm yếu của bạn so với JD — và bạn đang làm gì để cải thiện?",
        ],
    },
    {
        "day": "N5", "title": "Câu hỏi STAR",
        "prompts": [
            "⭐ STAR: Kể về lần phát hiện lỗi dữ liệu — nhớ lại S-T-A-R của bạn.",
            "⭐ STAR: Quy trình nào bạn đã cải thiện? Result có số cụ thể chưa?",
            "⭐ STAR: Lần phối hợp với Sales/F&B để xử lý công nợ — bạn đã làm gì?",
            "⭐ STAR: Đề xuất giải pháp dựa trên dữ liệu — kết quả đo lường được chưa?",
        ],
    },
    {
        "day": "N6", "title": "Câu hỏi kỹ thuật",
        "prompts": [
            "🔧 Doanh thu thấp hơn forecast 15% — bước phân tích đầu tiên của bạn là gì?",
            "🔧 Rolling Forecast vs Annual Budget — 1 điểm khác biệt quan trọng nhất?",
            "🔧 Support Marketing tính ROI promo: incremental GP − promo cost) / promo cost × 100.",
            "🔧 Build budget từ đầu — bạn sẽ hỏi ai đầu tiên và hỏi gì?",
        ],
    },
    {
        "day": "N7", "title": "Tổng duyệt",
        "prompts": [
            "🏁 Mock 90 giây: Tell me about yourself → tại sao FBP → điểm mạnh.",
            "🏁 Điểm khác biệt của bạn vs ứng viên cùng level — nhớ bộ ba: SAP + AI + AR.",
            "🏁 'Bạn biết gì về công ty chúng tôi?' — bạn sẽ trả lời thế nào?",
            "🏁 CV + Cover letter đã xong chưa? Subject email nộp đơn đã chuẩn chưa?",
        ],
    },
]

MOTIVATIONS = [
    "Mỗi câu luyện hôm nay = 1 câu tự tin hơn trong phỏng vấn. 💪",
    "FBP không xa — chỉ cần luyện đều mỗi ngày. 🎯",
    "AR → FBP: từ ghi nhận số sang tạo ra insight. Bạn đang trên đường đó. 🚀",
    "SAP + AI automation + cross-functional AR — bộ ba này hiếm lắm, dùng đi! ⭐",
    "Nhà tuyển dụng FBP muốn thấy tư duy, không chỉ kỹ năng. Luyện tư duy hôm nay nhé. 🧠",
]

def get_slot_label(hour: int) -> str:
    slots = {8: "☀️ Buổi sáng", 9: "🌤 Giữa sáng", 10: "📋 Trước họp", 11: "🕐 Sắp trưa",
             12: "🍱 Giờ nghỉ trưa", 13: "😴 Chống buồn ngủ", 14: "☕ Sau cơm trưa",
             15: "📈 Giữa chiều", 16: "🌇 Cuối buổi", 17: "🏠 Trước khi về"}
    return slots.get(hour, f"⏰ {hour}h")

def main():
    now = datetime.now()
    hour = now.hour
    day_of_week = now.weekday()  # 0=Mon … 6=Sun

    # Chọn topic theo ngày trong tuần (Mon=N1 … Sun=N7)
    topic = TOPICS[min(day_of_week, 6)]

    # Chọn prompt theo slot (8h→idx0, 9h→idx1, ...)
    slot_idx = max(0, min(hour - 8, len(topic["prompts"]) - 1))
    prompt = topic["prompts"][slot_idx]
    motivation = random.choice(MOTIVATIONS)
    slot_label = get_slot_label(hour)

    text = (
        f"{slot_label} — Luyện FBP 5 phút!\n\n"
        f"📅 {topic['day']} · {topic['title']}\n\n"
        f"{prompt}\n\n"
        f"💡 {motivation}\n\n"
        f"👉 Mở app luyện ngay: https://claude.ai"
    )

    resp = requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": text, "parse_mode": "HTML"},
        timeout=10,
    )
    resp.raise_for_status()
    print(f"[OK] Sent slot {hour}h — {topic['day']}: {prompt[:50]}...")

if __name__ == "__main__":
    main()
