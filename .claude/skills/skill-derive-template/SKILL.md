---
name: skill-derive-template
description: 現有 skill 的某個步驟會產出檔案，要把產出格式抽成樣板，並把該步驟改成照樣板產出時使用。未驗證。
---

## SOP

### Phase 1: 定位來源步驟

1-1. [Read] 讀取使用者指定 skill 的 `SKILL.md`
1-2. [Think] 定位會產出檔案的步驟，以及產出檔案的格式與存放路徑

### Phase 2: 撰寫樣板

2-1. [Delegate] 將產出格式交給 `skill-form-template` 撰寫骨架檔與範例檔

### Phase 3: 更新來源步驟

3-1. [Write] 依 `rules/步驟引用樣板路徑格式.md` 在來源步驟加入骨架檔、範例檔與產出路徑
3-2. [Write] 從來源步驟移除已寫進樣板的格式細節
3-3. [Think] 檢查來源步驟仍可執行，且沒有重複保留已寫進樣板的格式細節
