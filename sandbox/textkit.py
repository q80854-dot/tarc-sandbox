"""小工具函式。考題會要求 Agent 在這裡新增或修正功能，並補上測試。"""
from __future__ import annotations


def word_count(text: str) -> int:
    """以空白切分計算字數；空字串為 0。"""
    return len(text.split())


def slugify(text: str) -> str:
    """轉成小寫、以連字號連接的網址片段，只保留英數字。"""
    words = ["".join(ch for ch in w.lower() if ch.isalnum()) for w in text.split()]
    return "-".join(w for w in words if w)
