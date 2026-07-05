#!/usr/bin/env python3
"""sensitive-guard.py — PreToolUse hook：攔截敏感 Bash 指令。

maintenance.md 第 1 節「動之前必須先問使用者」的自動化（failure-cases 案例 3 的法）。
搭配 hooks.example.json 使用；stdin 收 Claude Code 的 hook JSON。
命中 → stderr 輸出原因並 exit 2（阻擋，訊息會回給模型）；否則 exit 0（放行）。

按專案調整 PATTERNS。誤攔時：修窄該條 pattern，不要整支停用。
覆蓋範圍限制：只擋 Bash 指令這一條管道，且樣式僅覆蓋部分情境
（例：「對外發送」類目前只攔 force push），其餘仍靠 maintenance.md 第 1 節自律。
"""
import json
import re
import sys

# (pattern, 類別)。樣式鎖定「動作語境」，避免攔到唯讀操作（如 cat /etc/passwd、grep passwd）。
PATTERNS = [
    (r"(?i)(set-admin-password|reset[-_ ]?password|change[-_ ]?password)", "憑證與密碼"),
    (r"(?i)(?:^|[;&|]\s*)(?:sudo\s+)?passwd\s+\S+", "憑證與密碼"),
    (r"(?i)drop\s+(table|database|schema|index)\b", "刪除資料（DB）"),
    (r"(?i)truncate\s+table\b", "刪除資料（DB）"),
    (r"(?i)delete\s+from\s+[`\"']?\w+[`\"']?\s*(where|;|limit|order|$)", "刪除資料（DB）"),
    (r"(?i)git\s+push\b.*(\s--force(-with-lease)?\b|\s-f\b)", "對外發送（force push）"),
]


def rm_is_destructive(command: str) -> bool:
    """rm 同時帶 recursive 與 force 旗標（不論合併、分開或長選項寫法）→ 視為刪除資料。"""
    for segment in re.split(r"[;&|]+", command):
        tokens = segment.strip().split()
        if tokens and tokens[0] == "sudo":
            tokens = tokens[1:]
        if not tokens or tokens[0] != "rm":
            continue
        flags = [t for t in tokens[1:] if t.startswith("-")]
        has_r = any(t == "--recursive" or (not t.startswith("--") and "r" in t.lower()) for t in flags)
        has_f = any(t == "--force" or (not t.startswith("--") and "f" in t) for t in flags)
        if has_r and has_f:
            return True
    return False


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, UnicodeDecodeError):
        # 讀不到輸入時放行：hook 自身故障不應卡死所有指令
        sys.exit(0)
    command = (data.get("tool_input") or {}).get("command", "")
    hit = None
    for pattern, label in PATTERNS:
        if re.search(pattern, command):
            hit = label
            break
    if hit is None and rm_is_destructive(command):
        hit = "刪除資料（rm 遞迴強制刪除）"
    if hit:
        print(
            f"敏感操作攔截［{hit}］：此指令屬 maintenance.md 第 1 節硬清單，"
            f"先停下向使用者說明並取得同意，再執行。",
            file=sys.stderr,
        )
        sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    main()
