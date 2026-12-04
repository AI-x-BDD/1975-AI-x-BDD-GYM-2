---
name: plan-with-class-diagram
description: 開始程式開發前先提出 Mermaid 類別圖，取得使用者確認後依依賴順序實作；未驗證。
---

## SOP

### Phase 1: 提出類別圖

1-1. [Delegate] 執行 `uv run scripts/java_class_outline.py --src <原始碼目錄> --entry <與需求最相關的類別>` 取得相關類別結構
1-2. [Read] 閱讀使用者需求，以及類別結構中與需求相關的檔案，界定本次開發範圍
1-3. [Think] 依 `rules/類別候選與職責劃分規則.md` 規劃類別與各類別職責
1-4. [Think] 依 `rules/類別關係與依賴規劃規則.md` 規劃類別關係與依賴順序
1-5. [Write] 依 `templates/class-diagram-proposal.md` 與 `templates/class-diagram-proposal.example.md` 在 `docs/class-diagrams/{功能名稱}.md` 寫出類別設計提案
1-6. [Think] 詢問使用者是否確認類別圖，並等待明確確認
1-7. [Think] 根據使用者回饋修訂類別圖，直到使用者確認

### Phase 2: 依確認的圖開發

2-1. [Think] 依類別依賴關係安排實作順序
2-2. [Write] 按實作順序建立或修改已確認類別圖中的類別
2-3. [Think] 檢查實作是否符合最後確認的類別圖

### Phase 3: 回報結果

3-1. [Think] 檢查完成的實作是否符合需求與最後確認的類別圖
3-2. [Write] 回報實作內容、依賴順序與尚未處理的項目
