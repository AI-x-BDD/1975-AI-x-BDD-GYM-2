# 1975-AI-x-BDD-GYM-2：Skill Engineering 與道館一 skills 優化紀錄

## 關於這個 repo

我在這個 repo 做了一套自己的 Skill Engineering，用來取代官方 `/skill-creator`。

用 `/skill-creator` 一次產生的 skill，常常把流程、規則和提示混在一起，看得懂但改不動。這套做法把 skill 拆成 SOP、Rule、Template、Script 四種部位，每種部位都有自己的格式規範，再由 `/skill-engineering` 判斷什麼時候該用哪一支 skill 來處理。

這份作品也記錄了我實際用它新建一支 skill，以及優化道館一三支 skills 的過程。

## 結構說明

| 路徑 | 內容 |
|---|---|
| `.claude/skills/` | Claude Code 使用的 skills |
| `.agents/skills/` | Codex／.agents 使用的 skills |
| `VERSION` | 官方 template 版本 |
| `gym1/before/` | 道館一三支 skills 的優化前版本，從道館一 repo 原封不動複製 |
| `gym1/after/` | 用 `/skill-engineering` 優化後的版本 |

> `.claude/skills/`、`.agents/skills/` 與 `VERSION` 是《AI x BDD》課程平台抓取與展示 skills 的固定位置，請勿更名、搬移或刪除。

## 道館作業

本 repo 用於繳交道館二（Skill 模組化工程）：

| 道館要求 | 對應內容 |
|---|---|
| 所有 skills 的 skill package | `.claude/skills/` |
| 自己做出的 `/skill-engineering` | `.claude/skills/skill-engineering/` |
| `/skill-engineering`「創建 Skill」的 commit | `53526ba` 建立 `create-pr` |
| `/skill-engineering`「優化 Skill」的 commit | `ade8b41` 優化道館一三支 skills |
| 道館一三支 skills 優化前後版本 | `gym1/before/`（`c5fa89b`）與 `gym1/after/`（`ade8b41`） |
| 一分鐘介紹影片 | 貼在課程平台道館頁 |

## Skill Engineering 的架構

`/skill-engineering` 不自己寫內容，它負責判斷工作類型、找出根因、提出方案，再交給七支 skill primitives 執行：

```mermaid
flowchart TD
    SE["/skill-engineering"] --> SOP["skill-form-sop<br/>寫 SOP"]
    SE --> DR["skill-derive-rule<br/>抽出規則"]
    SE --> DT["skill-derive-template<br/>抽出樣板"]
    SE --> DS["skill-derive-script<br/>抽出腳本"]
    DR --> FR["skill-form-rule<br/>規則檔格式"]
    DT --> FT["skill-form-template<br/>樣板格式"]
    DS --> FS["skill-form-script<br/>腳本格式"]
```

- **form**：定義某種部位應該長什麼樣子。
- **derive**：把 SOP 某一步的內容抽成該部位，再回頭改寫那一步去引用它。

| 部位 | 放什麼 | 判斷方式 |
|---|---|---|
| SOP | 依序執行的步驟 | 每個 skill 都有 |
| Rule | 某一步要遵守的要求 | 在講「做的時候要注意什麼」 |
| Template | 某一步產出檔案的格式 | 在講「做出來要長怎樣」 |
| Script | 某一步可以交給程式做的苦工 | 不需要判斷、每次做法都一樣 |

## Skills 與設計想法

### `skill-engineering`

- **用途**：新建 skill，或優化既有 skill。
- **使用時機**：要做一支新 skill，或發現某支 skill 的產出不符合預期時。
- **設計想法**：優化時先寫出預期、現況與根因，根因要指到具體的 skill 和部位，使用者確認後才動手，避免在步驟後面疊補丁。新建時從最簡單的 SOP 開始，真的需要才抽出其他部位。
- **驗證狀態**：已用於建立 `create-pr` 與優化道館一三支 skills；尚未用較弱的模型做負重測試。

### `skill-form-sop`

- **用途**：撰寫或修改 skill 的 SOP，只能有 Phase 與編號步驟，每一步標明 `[Read]`、`[Write]`、`[Think]` 或 `[Delegate]`。
- **使用時機**：寫任何 skill 的流程時。
- **設計想法**：SOP 是 skill 的脊椎，只放依序執行的動作。格式要求放在 `rules/SOP 格式規範.md`，只在寫草稿與檢查時載入。
- **驗證狀態**：已用較弱的模型測試並依結果修正兩次，詳見下方觀察。

### `skill-form-rule`

- **用途**：撰寫或修改 `rules/` 下的規則檔，每條規則都有 Rule Name、Description、Good Example、Bad Example。
- **使用時機**：寫任何規則檔時。
- **設計想法**：只有一句話的規則，AI 抓不準界線；加上可以對照的好壞範例，較弱的模型也能照做。
- **驗證狀態**：已用它重寫 `SOP 格式規範.md`，並依結果修正一次。

### `skill-derive-rule`

- **用途**：把某一步的規則抽成規則檔，並把那一步改成「依 `rules/檔名.md` 做某事」。
- **使用時機**：某一步的要求變多、步驟越寫越長時。
- **設計想法**：規則檔交給 `skill-form-rule` 寫；這支只負責搬移，以及回頭刪掉步驟裡已搬走的細節。
- **驗證狀態**：已用它展開自己的步驟 4-1。

### `skill-form-template`／`skill-derive-template`

- **用途**：定義樣板格式，以及把某一步的產出格式抽成樣板。
- **使用時機**：某一步會產出文件，而且希望每次產出的長相都一樣時。
- **設計想法**：每份樣板由骨架檔與範例檔組成，骨架只用 `{{ }}` 填位符號；引用時兩個檔案與產出路徑都要寫出來。
- **驗證狀態**：未驗證。已在建立 `create-pr` 時由 `/skill-engineering` 呼叫。

### `skill-form-script`／`skill-derive-script`

- **用途**：定義腳本格式，以及把某一步改成執行腳本。
- **使用時機**：某一步是不需要判斷的固定工作，交給程式更快、更穩時。
- **設計想法**：腳本只用單一 Python 檔，以 `uv run` 執行，依賴寫在檔案開頭；輸出要有數量上限，避免塞滿 AI 的 context。
- **驗證狀態**：未驗證。

### `plan-with-class-diagram`

- **用途**：寫程式前先提出 Mermaid 類別圖，使用者確認後依依賴順序實作。
- **使用時機**：開發會新增或調整多個類別的功能時。
- **設計想法**：課程中貫穿各單元的練習對象，四種部位都有：類別設計規則、提案樣板，以及列出相關類別結構的 Java 解析腳本。
- **驗證狀態**：未驗證；腳本已用小型 Java 範例測試。

### `create-pr`

- **用途**：分析目前分支的變更，寫出包含 Overview、說明、Diagram、補充說明的 PR 內文，確認後用 `gh` 建立 PR。
- **使用時機**：要把分支發成 PR 時。
- **設計想法**：由 `/skill-engineering` 建立。PR 內文格式抽成樣板；要求不多，所以沒有另建規則檔，也沒有腳本。
- **驗證狀態**：未驗證。

## 道館一 skills 優化前後

三支 skills 原本都是用 `/skill-creator` 的方式寫成：`SKILL.md` 是一段說明文，搭配 `references/` 裡的方法說明、驗證紀錄與原始 prompt。

用 `/skill-engineering` 優化後：

| Skill | 優化前 | 優化後 |
|---|---|---|
| `double-diamond-principle` | 說明文＋`references/`（方法、驗證、原始 prompt） | 4 個 Phase 的 SOP＋3 份規則檔（深度分級、證據與假設標示、方案取捨） |
| `trunk-based-development` | 說明文＋`references/`（方法、驗證、原始 prompt） | 4 個 Phase 的 SOP＋3 份規則檔（工作方式選擇、增量切分、整合與授權）＋交付回報樣板 |
| `git-conventional-commit` | 說明文＋`references/`（規範、驗證、原始 prompt） | 4 個 Phase 的 SOP＋3 份規則檔（提交拆分、提交訊息、提交安全） |

共同的改變：

- 流程改寫成 `## SOP` 的 Phase 與編號步驟，AI 知道自己做到哪一步。
- 判斷準則抽成 `rules/`，只在需要的步驟載入，每條都有好壞範例。
- `references/` 只保留官方來源，移除建立過程的紀錄。

## 實作觀察

用較弱的模型測試 skill 時，發現的問題大多出在 skill 本身，而不是模型：

- **一步寫兩件事，後半段會被跳過**：`skill-form-sop` 的步驟寫成「提出草稿，並畫出流程圖」，較弱的模型連續兩次沒畫流程圖。拆成兩步後就會照做。
- **沒有限制，AI 會自己加步驟**：產生 `plan-with-class-diagram` 時，AI 自行加了一整段需求外的「中途修改設計」流程。補上「只寫使用者要求的步驟」這條規則後改善。
- **規則寫得太絕對，會拆得太細**：「一條規則只講一個要求」讓 AI 把 10 行規範拆成 16 條。改成「一條規則只講一個主題」後變成 8 條。
- **出問題時修 skill，不修產出**：每次都回頭修產生問題的那支 skill，下一次就不會再犯，不需要每次手動修正 AI 的產出。

## 交流

這些 skills 歡迎直接取用，或依你的專案調整。如果有使用上的問題或改進建議，歡迎開 issue 與我討論。

---

## 官方宣告（以下區塊請保留）

本 repo 為[水球軟體學院](https://world.waterballsa.tw)《AI x BDD：規格驅動全自動化開發術》課程的學員產出，用於公告課程中道館作業的展示，並依[官方 Template](https://github.com/AI-x-BDD/aixbdd-skill-homework-template) 建立。

《AI x BDD：規格驅動全自動化開發術》課程四大特色：

1. **【軟工方法論＋結果導向】**
   只談 AI coding 不談軟工方法論，是不學無術！課程中強調結果導向的開發方法：只要訂好驗收標準，就可以 One-Shot 開發到位！
2. **【最完整的 SDD 概念與實作】**
   市面上最完整的 SDD 課程，一次教你 Skills、SDD、TDD、BDD 的知識與實踐，輕鬆實踐高效可靠全自動開發。
3. **【企業級實戰導入】**
   用企業級實踐導入高規格，不只學會工具，更知道如何舉一反三完全客製化企業專案需求。
4. **【課程教學方式與物超所值】**
   這是一堂理論、實務跟實戰三者兼具的 SDD 線上課程，用工作坊級別的學習體驗，不是只是教概念，而是直接帶著做！

[了解更多課程內容說明](https://waterballs.tw/Ghl6O)

## 開源專案：AI x BDD

水球老師把這套 AI x BDD 的方法論做成開源 pipeline skill：把產品迭代寫成 Gherkin，再一路帶到 RED → GREEN → REFACTOR。

覺得有幫助，歡迎給它一顆 Star：

[![Star Waterball-Software-Academy/aixbdd](https://img.shields.io/github/stars/Waterball-Software-Academy/aixbdd?style=social)](https://github.com/Waterball-Software-Academy/aixbdd)

## 相關問題洽詢管道

1. [水球軟體學院 LINE 官方帳號](https://lin.ee/STIsOLZ)
2. 客服信箱：[support@waterballsa.tw](mailto:support@waterballsa.tw)
3. [水球軟體學院（社群）Discord](https://discord.gg/Ymjz7NmZXn)

---

© 2026 水球球特務有限公司版權所有，侵害必究。
