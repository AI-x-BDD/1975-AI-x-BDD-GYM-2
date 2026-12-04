---
name: skill-derive-script
description: 現有 skill 的某個步驟可以改由 Python 腳本執行，要把它抽成腳本，並把該步驟改成執行腳本時使用。未驗證。
---

## SOP

### Phase 1: 定位來源步驟

1-1. [Read] 讀取使用者指定 skill 的 `SKILL.md`
1-2. [Think] 定位要改由腳本執行的步驟，確認腳本的輸入參數與輸出內容

### Phase 2: 撰寫腳本

2-1. [Delegate] 將輸入參數與輸出內容交給 `skill-form-script` 撰寫並測試腳本

### Phase 3: 更新來源步驟

3-1. [Write] 依 `rules/步驟引用腳本格式.md` 把來源步驟改成執行腳本
3-2. [Think] 檢查來源步驟仍可執行，且沒有保留已改由腳本完成的手動做法
