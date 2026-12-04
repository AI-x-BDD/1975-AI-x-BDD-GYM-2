# Rule File 撰寫格式規範

本規範適用於 skill 的 `rules/` 目錄下的規則檔。

## 每條 Rule 使用固定結構

### Description

- 檔案開頭用一級標題（`#`）寫出檔案名稱。
- 每條 Rule 用二級標題（`##`）寫出 Rule Name，名稱要說出具體要求。
- 每條 Rule 底下依序寫三個小節：`### Description`、`### Good Example`、`### Bad Example`。

### Good Example

````markdown
# API 回應規範

## 查無資源時回傳 HTTP 404

### Description

查無指定資源時，回傳 HTTP 404。

### Good Example

```text
HTTP/1.1 404 Not Found
```

### Bad Example

```text
HTTP/1.1 200 OK
```
````

### Bad Example

````markdown
# API 回應規範

## 規則一

查無指定資源時，回傳 HTTP 404。

好：HTTP/1.1 404 Not Found
壞：HTTP/1.1 200 OK
````

## Description 要明確到能判斷對錯

### Description

- 寫清楚適用的情況和要做到什麼，讓人能判斷某段內容有沒有遵守。
- 一條 Rule 只講一個要求；有多個要求時，拆成多條 Rule。

### Good Example

```text
API 查無指定資源時，回傳 HTTP 404。
```

### Bad Example

```text
API 遇到查無資源的情況時，要用適當的方式回應。
```

## Good Example 與 Bad Example 各用一個 code block

### Description

- Good Example、Bad Example 各用一個 code block 包起來。
- Bad Example 是 Good Example 的錯誤版本：兩者只差在違反規則的地方，其他內容相同，方便對照。
- 範例裡本身有 code block 時，外層改用四個反引號（````）包住。

### Good Example

````markdown
### Good Example

```text
HTTP/1.1 404 Not Found
```

### Bad Example

```text
HTTP/1.1 200 OK
```
````

### Bad Example

````markdown
### Good Example

HTTP/1.1 404 Not Found

### Bad Example

HTTP/1.1 200 OK
````
