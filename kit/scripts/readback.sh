#!/usr/bin/env bash
# readback.sh — 制度檔 read-back 驗證（failure-cases 案例 5 的法）
# 用法：bash readback.sh <檔案路徑>
# 輸出行數、sha256、頭尾各 5 行。使用者／驗收 agent 據此逐字比對剛寫入的內容。
set -euo pipefail

if [ "$#" -ne 1 ]; then
  echo "用法：bash readback.sh <檔案路徑>" >&2
  exit 1
fi

FILE="$1"
if [ ! -f "$FILE" ]; then
  echo "錯誤：檔案不存在：$FILE" >&2
  exit 1
fi

echo "=== read-back：$FILE ==="
echo "--- 行數 ---"
wc -l < "$FILE" | tr -d ' '
echo "--- sha256 ---"
if command -v shasum >/dev/null 2>&1; then
  shasum -a 256 "$FILE" | awk '{print $1}'
else
  sha256sum "$FILE" | awk '{print $1}'
fi
echo "--- 開頭 5 行 ---"
head -n 5 "$FILE"
echo "--- 結尾 5 行 ---"
tail -n 5 "$FILE"
echo "=== 完成：請逐字比對頭尾內容與行數，是否等於剛寫入的版本（看檔名存在不算驗證）==="
