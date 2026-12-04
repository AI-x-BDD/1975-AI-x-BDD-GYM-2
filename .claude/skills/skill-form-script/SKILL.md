---
name: skill-form-script
description: 撰寫或修改任一 skill 的 scripts/ Python 腳本時使用。腳本讓某個步驟改由程式執行，加快速度並讓結果穩定。未驗證。
---

## SOP

### Phase 1: 確定腳本與修改範圍

1-1. [Think] 依使用者需求定位目標 skill，確認 `scripts/` 下要新增或修改的腳本、輸入參數與輸出內容
1-2. [Read] 若目標腳本已存在，讀取現有內容

### Phase 2: 撰寫腳本

2-1. [Write] 依 `rules/Script File 撰寫格式規範.md` 新增或修改目標腳本
2-2. [Write] 建立一份最小測試資料，放在對話用的暫存位置

### Phase 3: 檢查腳本

3-1. [Delegate] 用測試資料執行腳本，取得輸出結果
3-2. [Think] 依 `rules/Script File 撰寫格式規範.md` 與使用者需求檢查腳本與輸出結果
3-3. [Write] 修正檢查發現的問題
