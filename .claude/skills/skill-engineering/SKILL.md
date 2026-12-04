---
name: skill-engineering
description: 要新建一支 skill，或要優化既有 skill 時使用。負責分析需求、找出問題根因，再編排 skill-form-sop、skill-derive-rule、skill-derive-template、skill-derive-script 完成修改。未驗證。
---

## SOP

### Phase 1: 判斷工作類型

1-1. [Think] 依使用者需求判斷是新建 skill，還是優化既有 skill

### Phase 2: 找出根因

2-1. [Read] 優化時，讀取使用者描述的問題，以及相關 skill 的 `SKILL.md`、`rules/`、`templates/`、`scripts/`
2-2. [Think] 優化時，依 `rules/根因分析規則.md` 找出預期與現況的落差，以及造成落差的 skill 與部位
2-3. [Think] 優化時，向使用者說明預期、落差與根因，並等待明確確認

### Phase 3: 提出編排方案

3-1. [Think] 依 `rules/部位編排規則.md` 決定 SOP 要怎麼寫或怎麼改，以及哪些步驟要抽出規則、樣板或腳本
3-2. [Write] 在對話中列出修改方案，寫明每項修改由哪支 skill 負責
3-3. [Think] 詢問使用者是否確認修改方案，並等待明確確認

### Phase 4: 執行修改

4-1. [Delegate] 將 SOP 的撰寫或修改交給 `skill-form-sop`
4-2. [Delegate] 將方案中要抽出的規則交給 `skill-derive-rule`
4-3. [Delegate] 將方案中要抽出的樣板交給 `skill-derive-template`
4-4. [Delegate] 將方案中要抽出的腳本交給 `skill-derive-script`

### Phase 5: 檢查結果

5-1. [Think] 依 `rules/部位編排規則.md` 檢查修改後的 skill
5-2. [Write] 修正檢查發現的問題
