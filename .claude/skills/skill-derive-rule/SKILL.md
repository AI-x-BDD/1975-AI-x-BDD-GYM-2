---
name: skill-derive-rule
description: 現有 skill 的某個步驟抽出規則，寫成規則檔，並把該步驟改成去讀這個規則檔時使用。
---

## SOP

### Phase 1: 定位來源步驟

1-1. [Read] 讀取使用者指定 skill 的 `SKILL.md`
1-2. [Think] 定位使用者指定的步驟及其所屬 Phase

### Phase 2: 擷取規則內容

2-1. [Think] 從指定步驟區分可獨立遵循的規則與流程指示
2-2. [Think] 整理要交給 `skill-form-rule` 的規則內容及來源步驟

### Phase 3: 撰寫規則檔

3-1. [Delegate] 將規則內容與來源資訊交給 `skill-form-rule` 撰寫規則檔

### Phase 4: 更新來源步驟

4-1. [Write] 依 `rules/步驟引用規則檔路徑格式.md` 在來源步驟加入規則檔路徑
4-2. [Write] 從來源步驟移除已搬到規則檔的細節
4-3. [Think] 檢查來源步驟仍可執行，且沒有重複保留已搬走的規則細節
