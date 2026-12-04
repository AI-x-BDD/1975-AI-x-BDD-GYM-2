# SOP 格式規範

## SOP 流程放在 `SKILL.md` 的 `## SOP` 標題下，並只包含 Phase 與步驟

### Description

- `SKILL.md` 若包含執行流程，必須將流程放在 `## SOP` 標題底下。
- `## SOP` 底下只能有 `### Phase` 標題與編號步驟，不得加入說明段落、摘要、注意事項、範例或流程圖。

### Good Example

```text
## SOP

### Phase 1: 準備

1-1. [Read] 讀取需求.md
```

### Bad Example

```text
## SOP

### Phase 1: 準備

開始前先確認需求完整。

1-1. [Read] 讀取需求.md
```

## Phase 標題使用 `### Phase N: 階段名稱` 格式

### Description

每個 Phase 標題都必須使用三級標題，並依序包含 `Phase`、編號、冒號和階段名稱。

### Good Example

```text
### Phase 1: 準備
```

### Bad Example

```text
### Phase 1 準備
```

## Phase 與步驟編號依序反映流程

### Description

- Phase 編號必須從 1 開始，並按照流程順序每次增加 1。
- 步驟編號格式為 `N-N`；前半部等於所屬 Phase 編號。
- 每個 Phase 的步驟後半部從 1 開始，並在該 Phase 內連續遞增。

### Good Example

```text
### Phase 1: 準備

1-1. [Read] 讀取需求.md
1-2. [Think] 整理需求

### Phase 2: 撰寫

2-1. [Write] 撰寫規格.md
```

### Bad Example

```text
### Phase 1: 準備

1-1. [Read] 讀取需求.md
1-2. [Think] 整理需求

### Phase 3: 撰寫

3-1. [Write] 撰寫規格.md
```

## 流程步驟使用 `N-N. [標籤] 動作` 格式

### Description

每個步驟都必須依序寫出 Phase 編號與步驟編號、句點、單一標籤和動作。

### Good Example

```text
1-1. [Read] 讀取需求.md
```

### Bad Example

```text
1-1 [Read] 讀取需求.md
```

## 依步驟的主要動作選用一個標籤

### Description

每個步驟必須且只能使用一個符合主要動作的標籤：

| 標籤 | 使用時機 |
|---|---|
| `[Read]` | 讀取或檢視資訊、檔案或資料 |
| `[Write]` | 建立、修改或輸出內容 |
| `[Think]` | 分析、判斷、規劃或檢查 |
| `[Delegate]` | 將明確任務交由 script 或其他 skill 執行，並指出受託執行者 |

### Good Example

```text
1-1. [Delegate] 將 lint 檢查交由 lint-check skill 執行
```

### Bad Example

```text
1-1. [Think] 將 lint 檢查交由 lint-check skill 執行
```

## 步驟以一個明確動作描述工作

### Description

- 標籤後必須直接寫出明確動作，讓讀者能看出該步驟要執行什麼。
- 一個步驟只能描述一個主要動作；需要執行多個動作時，必須拆成多個步驟。

### Good Example

```text
1-1. [Read] 讀取需求.md
```

### Bad Example

```text
1-1. [Read] 讀取需求.md，接著讀取設計.md
```

## 步驟指出工作的對象或產出

### Description

每個步驟必須指出要處理的對象或要產生的內容，讓執行者不必依賴未說明的上下文。

### Good Example

```text
1-1. [Write] 在 README.md 新增安裝步驟
```

### Bad Example

```text
1-1. [Write] 新增安裝步驟
```

## SOP 只列出完成使用者明確要求所需的步驟

### Description

若使用者只要求建立 `README.md`，流程就只列出完成該需求所需的步驟，不得自行加入未被要求的額外流程。

### Good Example

```text
## SOP

### Phase 1: 建立文件

1-1. [Write] 建立 README.md
```

### Bad Example

```text
## SOP

### Phase 1: 建立文件

1-1. [Write] 建立 README.md
1-2. [Delegate] 將網站部署到正式環境
```
