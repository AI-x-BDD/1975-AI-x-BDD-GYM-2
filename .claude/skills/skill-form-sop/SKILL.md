---
name: skill-form-sop
description: 撰寫或修改任一 skill 的 SOP（流程）時使用。負責把使用者想讓 AI 執行的工作，整理成符合格式的 Phase 與步驟，寫入該 skill 的 SKILL.md。
---

## SOP

### Phase 1: 理解目標 skill

1-1. [Read] 檢查是否已有使用者要的 skill：有就讀取它的 SKILL.md（修改），沒有就當成新建
1-2. [Think] 想清楚這支 skill 要幫使用者完成什麼事、開始時會拿到什麼、最後要交出什麼
1-3. [Think] 把這件事拆成幾個階段與步驟，並替每一步決定是 Read、Write、Think 還是 Delegate

### Phase 2: 提案並取得共識

2-1. [Write] 依 `rules/SOP 格式規範.md` 在對話中提出 SOP 草稿
2-2. [Write] 在對話中以 Mermaid flowchart 呈現草稿的流程
2-3. [Think] 根據使用者回饋修訂草稿，直到使用者確認

### Phase 3: 寫入並檢查

3-1. [Write] 將確認後的 SOP 寫入目標 skill 的 SKILL.md
3-2. [Think] 依 `rules/SOP 格式規範.md` 檢查寫入結果，修正不符合項目
