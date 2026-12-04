---
name: create-pr
description: 要把目前分支發成 GitHub PR 時使用。分析分支變更後，寫出包含 Overview、說明、Diagram 與補充說明的 PR 內文，經使用者確認再以 gh 建立 PR；未驗證。
---

## SOP

### Phase 1: 分析變更

1-1. [Read] 讀取目前分支相對於 base branch 的 commit 紀錄與 diff
1-2. [Think] 整理這個 PR 做了哪些事，以及有哪些項目因故未完成
1-3. [Think] 判斷這個 PR 的內容適合用哪一種 diagram 呈現給 reviewer

### Phase 2: 撰寫 PR 內容

2-1. [Write] 在對話中寫出 PR 標題
2-2. [Write] 依 `templates/pr-body.md` 與 `templates/pr-body.example.md` 在 `.git/pr-body.md` 寫出 PR 內文
2-3. [Think] 詢問使用者是否確認 PR 標題與 `.git/pr-body.md` 內文，並等待明確確認

### Phase 3: 發出 PR

3-1. [Delegate] 執行 `git push -u origin <目前分支>` 推送目前分支
3-2. [Delegate] 執行 `gh pr create --base <base branch> --title <確認後的標題> --body-file .git/pr-body.md` 建立 PR
3-3. [Write] 回報建立完成的 PR 連結
