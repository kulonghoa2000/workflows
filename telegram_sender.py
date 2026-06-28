#!/usr/bin/env python3
# telegram_sender.py
# Sends a daily FBP practice prompt to a Telegram chat.
# Requires environment variables TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID

import os
import random
import requests
from datetime import datetime
from new_days import DAYS  # if running in same package, adjust import as needed

MOTIVATIONS = [
    "Mỗi câu luyện hôm nay = 1 câu tự tin hơn trong phỏng vấn. 💪",
    "FBP không xa — chỉ cần luyện đều mỗi ngày. 🎯",
    "AR → FBP: từ ghi nhận số sang tạo ra insight. Bạn đang trên đường đó. 🚀",
    "SAP + AI automation + cross-functional AR — bộ ba này hiếm lắm, dùng đi! ⭐",
    "Nhà tuyển dụng FBP muốn thấy tư duy, không chỉ kỹ năng. Luyện tư duy hôm nay nhé. 🧠",
]

def get_slot_label(hour: int) -> str:
    slots = {
        8: "☀️ Buổi sáng", 9: "🌤 Giữa sáng", 10: "📋 Trước họp", 11: "🕐 Sắp trưa",
        12: "🍱 Giờ nghỉ trưa", 13: "😴 Chống buồn ngủ", 14: "☕ Sau cơm trưa",
        15: "📈 Giữa chiều", 16: "🌇 Cuối buổi", 17: "🏠 Trước khi về"
    }
    return slots.get(hour, f"⏰ {hour}h")

def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        raise EnvironmentError("Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID environment variables")

    now = datetime.now()
    hour = now.hour
    day_of_week = now.weekday()  # 0=Mon … 6=Sun

    topic = DAYS[min(day_of_week, len(DAYS)-1)]
    slot_idx = max(0, min(hour - 8, len(topic.get("prompts", [])) - 1))
    prompt = topic.get("prompts", ["Hôm nay luyện FBP!"])[slot_idx]
    motivation = random.choice(MOTIVATIONS)
    slot_label = get_slot_label(hour)

    text = (
        f"{slot_label} — Luyện FBP 5 phút!\n\n"
        f"📅 {topic['label']} · {topic['title']}\n\n"
        f"{prompt}\n\n"
        f"💡 {motivation}\n\n"
        f"👉 Mở app luyện ngay: https://claude.ai"
    )

    resp = requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        json={"chat_id": chat_id, "text": text},
        timeout=10,
    )
    resp.raise_for_status()
    print(f"[OK] Sent slot {hour}h — {topic['label']}: {prompt[:50]}...")

if __name__ == "__main__":
    main()
