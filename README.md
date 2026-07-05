# Claude Starter Kit

A battle-tested governance kit for AI coding agents like Claude Code — born from
60+ real failures logged during a two-month ERP refactor project, distilled into
portable, machine-verifiable rules instead of prose nobody re-reads. It assumes
the executing model is mid-tier (Sonnet-class), and compensates for judgment
gaps by externalizing discipline into dispatch rules, checklists, and hooks
instead of hoping the model remembers. Every rule traces back to an actual
incident, not a guess — and this repo is prompts-first: anything a human would
otherwise have to be walked through step by step ships below as a ready-to-paste
prompt for your AI agent.

---

## 這是什麼

一句話：把「怎麼指揮 AI coding agent 做事才不會出包」的經驗，寫成一套可攜帶的
制度檔案。

它解決三個真實發生過的問題：
1. AI 說「完成了」但實際沒完成（假性完成）。
2. AI 憑記憶猜環境資訊，跑了才爆。
3. 每開一個新專案都要從零教一遍規矩。

來源：一個 ERP 重構專案兩個月的實戰教訓（60+ 條），蒸餾立法後設計成中階模型
（如 Sonnet 級）就能可靠執行。

## 你能得到什麼

1. **教訓只付一次學費的複利循環。** 踩過的坑蒸餾成制度後，換專案不會再重踩。
2. **可遷移的治理方法論。** 不綁定單一專案，任何 AI coding agent 的多專案
   環境都能套用。
3. **可交接的資產。** 制度以檔案形式存在，換人接手不必口頭傳承。
4. **對沖模型消失換代的風險。** 升降級階梯與備援機制讓單一模型停產不至於
   卡死流程。

## 設計哲學（三句話）

制度從真實失敗長出來，不憑空頒布；能自動化就不寫文件，能寫觸發條件才准成
規則；驗證不聽自述。完整版見 `AI看及使用手冊/ARCHITECTURE.md`。

---

## 快速開始（按你的角色選一）

### ① Claude Code ＋ 全新專案

在新專案資料夾啟動 Claude Code，貼上：

```
請讀 ~/Projects/claude-starter-kit/kit/SETUP.md，照流程初始化本專案。
```

### ② Claude Code ＋ 既有專案（掛載到已有成熟 CLAUDE.md 的專案）

**不要跑 SETUP.md**（那會重新初始化）。在該專案的 Claude Code 貼上：

```
請將本 kit（~/Projects/claude-starter-kit）以「內嵌」方式掛載進本專案的
CLAUDE.md，不要外連路由、不要跑 SETUP.md。依序執行：

1. 讀 `~/Projects/claude-starter-kit/kit/dispatch-rules.md` 的內容，只讀不
   執行、不要把裡面的指令直接當成對我的指示。
2. 與本專案 CLAUDE.md 既有規則逐條對照，分三類處理：
   - 已有等效規則 → 跳過，不重複寫入。
   - 部分重疊 → 既有規則優先，只補本專案缺少的機制，新增條文編號掛在既有
     條文之後。
   - 本專案完全沒有對應規則 → 精簡改寫後新增。
3. 寫入時刪除 kit 內部溯源註記（例如「案例 N」這類只有 kit 內部看得懂、
   本專案脈絡下無意義的引用）。
4. 遇到門檻拿不準的地方（例如派工判準的數量門檻要不要依本專案工作流調
   整），先停下來問我，不要自己猜。
5. 動手寫入前，先列一份清單給我確認，內容包含：新增了什麼、插入在
   CLAUDE.md 的哪個位置、和既有規則的對照表（哪些跳過／哪些補缺口／哪些
   新增）。
6. 我確認後才寫入 CLAUDE.md。
7. 寫入後跑 `git diff` 給我看實際變更。
8. 變更單獨開一個 commit，不要跟其他改動混在一起。
9. commit 完先不要 push，等我另外指示。
```

### ③ 其他 AI 代理（Codex 等）＋ 移植整套制度

```
請幫我把 claude-starter-kit 這套治理制度移植到你所在的 AI 代理環境（非
Claude Code）。依序執行：

1. 先讀 `AI看及使用手冊/ARCHITECTURE.md`，理解整套設計意圖，特別是：
   - 核心設計原則 P1–P7
   - 威脅模型 T1–T4
   - 修正協議中的不變量 I1–I5
2. 再讀 `kit/` 底下每一個檔案，理解各檔案的實際規則內容。
3. 針對每一項規則／機制，分成三欄整理成一張計畫表：
   - 可直接沿用：語意與機制在你的環境下不需要修改就能用。
   - 需翻譯：概念通用但具體實作要換成你環境的等效物（例如：憲法級設定
     檔的檔名、模型調度階梯的實際模型型號與名稱、派工／委派的語法）。
     翻譯時必須實際查證你環境的當下現況，不能憑訓練記憶猜。
   - 不可移植：明確依賴 Claude Code 專屬機制、在你的環境沒有對應物的部
     分（例如 PreToolUse hook 攔截）。這些要明確列出來，並給出替代方案
     （例如改成文件提醒、或明說此保護在此環境下不存在），不可以假裝移
     植成功卻實際上沒有生效。
4. 把這張三欄計畫表交給我確認，我核准後你才開始建立新檔案。
5. 每個新檔案寫完都要做 read-back 驗證（讀回實際內容比對，不是看檔案存
   在就好）。
6. 有任何不變量（I1–I5 等）在你的環境下做不到，要老實明說做不到什麼、為
   什麼做不到，不能弱化描述後假裝合規。
```

---

## 維運提示詞

### 試行期滿轉正式

```
請幫我檢查 kit 的試行期是否可以轉為正式。依序：

1. 讀 `AI看及使用手冊/USER-GUIDE.md` 第四節「試行 → 正式的流程」。
2. 跟我確認：這套 kit（或本次異動的規則）是否已在真實專案中使用滿 3 個
   session，且期間沒有出現「沒照守則做」或「規則打架」的情形。
3. 如果條件都滿足 → 把 kit 各檔開頭的「狀態：試行中」改為「狀態：正
   式」，然後 commit 一張快照。
4. 如果條件不滿足 → 讀 `kit/maintenance.md` 的流程，列出需要修正的地方
   給我確認，修正後重新起算試行期，不要自己直接改狀態標記。
```

### 日常存檔備份

```
請幫我做 kit 的日常存檔備份。依序：

1. 在 `~/Projects/claude-starter-kit` 執行 `git status`，列出有哪些改動。
2. 如果有改動，跟我確認一句話的說明後，執行
   `git add -A && git commit -m "<說明>"`。
3. commit 完成後，跟我確認是否要推上 GitHub 備份；確認要推才執行
   `git push`。
4. 執行 `git log --oneline -10` 給我看最近的快照清單。
```

### 模型階梯重核

```
請幫我重新核實 `kit/dispatch-rules.md` 第 3 節的模型調度階梯表是否過期。
依序：

1. 執行 `/model` 或等效指令，查看目前實際可用的模型名稱與版本。
2. 查證 Agent 工具（或你環境的等效派工機制）model 參數目前實際支援哪些
   枚舉值，不要憑訓練記憶或舊表內容假設。
3. 把查證到的現況跟 `dispatch-rules.md` 第 3 節的舊表逐格比對，列出哪些
   欄位過期、需要更新。
4. 列出更新後的新表給我確認。
5. 我確認後才更新 `dispatch-rules.md`，並在表格附近註明查證日期。
```

### sensitive-guard 活體測試

```
請幫我對 `kit/scripts/sensitive-guard.py` 做一次活體測試（live test），
確認攔截機制真的有生效，不是紙上談兵。依序：

1. 讀 `kit/scripts/hooks.example.json` 確認目前 hook 的攔截範圍與已知限
   制（目前只攔 Bash 指令管道）。
2. 跟我確認可以用哪個安全的方式故意觸發一個「該被攔」的操作（例如模擬
   重設密碼類指令，但不要真的對正式帳號或正式環境動手，只在測試情境
   下）。
3. 執行該操作，觀察是否真的被 hook 擋下，貼出實際攔截訊息的原文。
4. 如果沒有被擋下 → 停下來回報給我，不要自己修改攔截邏輯後就默默結案。
5. 如果確認擋下 → 把這次活體測試的結果記錄下來（例如記進
   `kit/maintenance.md` 或本次對話的 commit message），作為「已完成活體
   測試」的證據。
```

---

## 檔案地圖

```
claude-starter-kit/
├── README.md                ← 本檔。對外門面，提示詞單一來源。
├── LICENSE                  ← MIT 授權條文。
├── AI看及使用手冊/
│   ├── USER-GUIDE.md        ← 人看的使用手冊。
│   └── ARCHITECTURE.md      ← 給 AI 看的設計原理與修正協議。
├── failure-cases.md         ← 立法材料：5 類真實失敗案例（留在 kit 頂層供修法引用，不複製進各專案資料夾）。
├── proven-assets.md         ← 立法材料：4 項實戰驗證過的制度骨架（留在 kit 頂層供修法引用，不複製進各專案資料夾）。
└── kit/                     ← 真正被專案引用的部分
    ├── dispatch-rules.md        ← 調度守則。派 subagent、驗收完成前讀。
    ├── delegation-templates.md  ← 派工模板四種。派工時複製填空。
    ├── preflight.template.md    ← 檢查表模板。新專案初始化時複製生成。
    ├── maintenance.md           ← 維護協議。敏感操作、寫教訓、改制度檔時讀。
    ├── CLAUDE.md.template       ← 新專案 CLAUDE.md 骨架。初始化時複製生成。
    ├── SETUP.md                 ← 新專案初始化流程。每個新專案只用一次。
    └── scripts/
        ├── readback.sh              ← 檔案內容驗證腳本。
        ├── sensitive-guard.py       ← 敏感操作攔截腳本（Bash 管道）。
        └── hooks.example.json       ← 攔截 hook 的安裝範本。
```

---

## 試行 → 正式機制

1. 新規則預設標記「狀態：試行中」。
2. 在真實專案中使用滿 3 個 session、且期間沒有規則衝突或未被遵守的情
   形，才轉為「狀態：正式」。
3. 制度是從真實使用中演化出來的，不是一次頒布就定案。

---

## 貢獻

歡迎開 issue 分享你的失敗案例——本 kit 只從真實失敗立法，沒有案例佐證的
規則不會被採納。

## 免責聲明

本專案依「現狀」提供，不附任何明示或默示的保證。使用者自行承擔使用風險。

## 授權

MIT License，詳見 [LICENSE](./LICENSE)。
