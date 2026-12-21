"""Lập kế hoạch kịch bản Shorts tiếng Việt — code gốc, thư viện chuẩn.

Ước lượng thời lượng thoại, chấm hook 0–2 giây, chia phụ đề SRT,
chấm QC theo thang 100 với các lỗi phủ quyết.
"""
from __future__ import annotations

import re

# Tốc độ đọc thoại tiếng Việt tự nhiên cho Shorts (từ/giây)
WORDS_PER_SECOND = 2.6
CONFLICT_WORDS = ["nhưng", "mà", "đừng", "sai", "thật ra", "bất ngờ", "khóc", "giận",
                  "trả lại", "không ngờ", "chỉ", "duy nhất", "cuối cùng"]


def count_words(text: str) -> int:
    return len(re.findall(r"\S+", text or ""))


def estimate_seconds(text: str, wps: float = WORDS_PER_SECOND) -> float:
    if wps <= 0:
        raise ValueError("wps phải dương")
    return round(count_words(text) / wps, 1)


def score_hook(hook: str) -> dict:
    """Chấm hook mở đầu 0–10: ngắn, có xung đột/câu hỏi, đọc kịp 2 giây."""
    words = count_words(hook)
    if words == 0:
        return {"diem": 0, "ly_do": ["Hook trống"]}
    score, reasons = 0, []
    if words <= 8:
        score += 4; reasons.append("Ngắn, đọc kịp 2 giây đầu")
    elif words <= 12:
        score += 2; reasons.append("Hơi dài cho 2 giây đầu")
    else:
        reasons.append("Quá dài, khán giả chưa kịp hiểu đã lướt")
    low = hook.lower()
    if any(w in low for w in CONFLICT_WORDS):
        score += 4; reasons.append("Có yếu tố xung đột/bất ngờ")
    if "?" in hook or "!" in hook:
        score += 2; reasons.append("Có dấu câu tạo cảm xúc/câu hỏi")
    return {"diem": min(score, 10), "so_tu": words, "ly_do": reasons}


def _ts(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000); m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def make_srt(lines: list[str], wps: float = WORDS_PER_SECOND, gap: float = 0.15) -> str:
    """Chia các dòng thoại thành phụ đề SRT nối tiếp theo thời lượng ước tính."""
    if not lines:
        raise ValueError("Cần ít nhất một dòng thoại")
    out, t = [], 0.0
    for i, line in enumerate(lines, 1):
        dur = max(0.8, count_words(line) / wps)
        out.append(f"{i}\n{_ts(t)} --> {_ts(t + dur)}\n{line.strip()}\n")
        t += dur + gap
    return "\n".join(out)


def qc_score(*, duration_s: float, hook_score: int, has_music: bool,
             subtitles_synced: bool, static_title_card: bool = False,
             copyright_clean: bool = True) -> dict:
    """QC thang 100, ngưỡng đăng ≥95. Lỗi phủ quyết: bản quyền, title card tĩnh."""
    veto = []
    if not copyright_clean:
        veto.append("Bản quyền chưa sạch")
    if static_title_card:
        veto.append("Có title card tĩnh ở đầu")
    score = 100
    if not 18 <= duration_s <= 25:
        score -= 10
    score -= max(0, (10 - hook_score)) * 2
    if not has_music:
        score -= 8
    if not subtitles_synced:
        score -= 10
    score = max(0, score)
    return {"diem": score, "loi_phu_quyet": veto,
            "duoc_dang": score >= 95 and not veto}


def plan_script(hook: str, lines: list[str]) -> dict:
    """Tổng hợp kế hoạch: hook + toàn bộ thoại + SRT + nhận xét độ dài."""
    full = " ".join([hook] + lines)
    secs = estimate_seconds(full)
    return {"hook": score_hook(hook), "tong_so_tu": count_words(full),
            "thoi_luong_uoc_tinh_s": secs,
            "trong_khung_18_25s": 18 <= secs <= 25,
            "srt": make_srt([hook] + lines)}
