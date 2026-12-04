# Template File 撰寫格式規範

## 每份樣板由骨架檔與範例檔組成

### Description

- 骨架檔放在 `templates/樣板名稱.副檔名`。
- 範例檔放在 `templates/樣板名稱.example.副檔名`，副檔名與骨架檔相同。

### Good Example

```text
templates/class-diagram-proposal.md
templates/class-diagram-proposal.example.md
```

### Bad Example

```text
templates/class-diagram-proposal.md
templates/example-proposal.txt
```

## 骨架檔只用填位符號標出要填的內容

### Description

- 要由 AI 填入的地方，使用 `{{欄位名稱}}` 填位符號，欄位名稱說出要填什麼。
- 骨架檔不寫給 AI 看的說明文字；說明寫在欄位名稱裡。

### Good Example

```markdown
# {{功能名稱}} 類別設計

## 類別圖

{{Mermaid 類別圖}}
```

### Bad Example

```markdown
# 功能名稱（請在這裡填入功能名稱）

## 類別圖

在這裡畫出 Mermaid 類別圖，記得要包含所有類別。
```

## 範例檔是把骨架檔填完的樣子

### Description

- 範例檔的區塊與順序和骨架檔完全相同。
- 每個填位符號都換成真實、具體的內容，不留下任何 `{{ }}`。

### Good Example

````markdown
# 訂單結帳 類別設計

## 類別圖

```mermaid
classDiagram
    OrderService --> OrderRepository
```
````

### Bad Example

````markdown
# 訂單結帳 類別設計

## 類別圖

{{Mermaid 類別圖}}

## 備註

```mermaid
classDiagram
    OrderService --> OrderRepository
```
````
