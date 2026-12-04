---
name: git-conventional-commit
description: 要依 Conventional Commits 草擬 commit 訊息、規劃提交拆分或執行 git commit 時使用。檢查實際變更後規劃獨立提交、判斷 breaking change，並在使用者授權範圍內提交；不會 push 或改寫歷史。未驗證。
---

## SOP

### Phase 1: 檢查變更

1-1. [Read] 讀取專案 AGENTS.md、CLAUDE.md、貢獻指南與 commitlint 設定中的提交規範
1-2. [Read] 執行 `git status --short --branch`、`git diff`、`git diff --cached` 檢視 staged、unstaged 與 untracked 變更
1-3. [Read] 執行 `git log -5 --format=%s` 讀取近期提交訊息風格

### Phase 2: 規劃提交

2-1. [Think] 依 `rules/提交拆分規則.md` 將變更規劃成一或多個獨立提交
2-2. [Think] 依 `rules/提交訊息規則.md` 判斷每個規劃提交是否為 breaking change
2-3. [Write] 依 `rules/提交訊息規則.md` 在對話中列出每個規劃提交的訊息與包含的檔案或 hunk
2-4. [Think] 判斷使用者要求的是草擬訊息還是實際提交：只要求草擬時結束流程，要求提交時進入 Phase 3

### Phase 3: 執行提交

3-1. [Think] 依 `rules/提交安全規則.md` 檢查下一個規劃提交要包含的變更
3-2. [Write] 依 `rules/提交安全規則.md` stage 該規劃提交的變更
3-3. [Delegate] 執行專案設定的測試與 lint 命令檢查 staged 變更
3-4. [Write] 將該規劃提交的訊息寫入暫存訊息檔，並執行 `git commit -F <訊息檔>`
3-5. [Think] 檢查是否還有未提交的規劃提交，有就回到 3-1

### Phase 4: 回報

4-1. [Write] 在對話中回報提交拆分理由、每個提交的訊息、檢查結果、commit SHA 與剩餘工作目錄狀態
