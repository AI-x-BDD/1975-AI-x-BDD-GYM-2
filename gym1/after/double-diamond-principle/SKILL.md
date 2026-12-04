---
name: double-diamond-principle
description: 遇到需求模糊、有實質取捨或高風險的軟體工作時使用。以 Double Diamond 的 Discover、Define、Develop、Deliver 四階段理解問題、定義可驗收的成功條件、比較方案並小步交付驗證；明確低風險的小修改會走精簡流程。未驗證。
---

## SOP

### Phase 1: Discover

1-1. [Think] 依 `rules/深度分級規則.md` 判斷任務的深度等級
1-2. [Read] 讀取與任務相關的規格、程式、紀錄與已連接資料
1-3. [Think] 依 `rules/證據與假設標示規則.md` 整理受影響者、現行流程、已知事實與未知假設
1-4. [Write] 依 `rules/深度分級規則.md` 在對話中向使用者提出關鍵問題

### Phase 2: Define

2-1. [Write] 在對話中以可觀察的現象寫出問題、範圍、限制與非目標
2-2. [Write] 依 `rules/證據與假設標示規則.md` 在對話中以 Given/When/Then 寫出可驗收的成功條件

### Phase 3: Develop

3-1. [Think] 依 `rules/方案取捨規則.md` 比較候選方案
3-2. [Write] 在對話中寫出方案比較與選擇理由

### Phase 4: Deliver

4-1. [Write] 實作選定方案中最小、可檢查的範圍
4-2. [Think] 對照 2-2 的成功條件驗證實作成果
4-3. [Think] 依 `rules/深度分級規則.md` 判斷新證據是否改變問題或範圍，改變時回到 Phase 1 或 Phase 2
4-4. [Write] 依 `rules/證據與假設標示規則.md` 在對話中回報成果、支持證據、驗證結果與尚存假設
