---
name: trunk-based-development
description: 在 Git 專案以 Trunk-Based Development 開發時使用。檢查分支與測試現況、選擇直接主幹或短期分支、把需求切成可安全整合的小增量並逐一驗證，處理未完成功能與大型重構；不會自行 push 或 merge。未驗證。
---

## SOP

### Phase 1: 檢查現況

1-1. [Read] 讀取專案 AGENTS.md、CLAUDE.md、貢獻指南與 CI 設定
1-2. [Read] 執行 `git status --short --branch` 與 `git branch --show-current` 確認 trunk、目前分支與工作目錄狀態
1-3. [Delegate] 執行專案測試命令，記錄開發前的基準結果

### Phase 2: 規劃增量

2-1. [Think] 依 `rules/工作方式選擇規則.md` 決定直接在主幹開發或開短期分支
2-2. [Think] 依 `rules/增量切分規則.md` 將需求切成小增量，並為每個增量寫出驗收條件
2-3. [Write] 在對話中列出工作方式、各增量與驗收條件

### Phase 3: 逐步交付

3-1. [Write] 實作下一個增量
3-2. [Delegate] 執行該增量相關的測試與專案要求的 gate
3-3. [Think] 依 `rules/整合與授權規則.md` 判斷該增量能否整合
3-4. [Think] 檢查是否還有未完成的增量，有就回到 3-1

### Phase 4: 回報

4-1. [Write] 依 `templates/交付回報.md` 與 `templates/交付回報.example.md` 在對話中寫出交付回報
