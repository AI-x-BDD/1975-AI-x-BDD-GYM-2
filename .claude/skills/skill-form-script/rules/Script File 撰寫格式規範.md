# Script File 撰寫格式規範

## 腳本是放在 scripts/ 的單一 Python 檔

### Description

- 腳本只用 Python，一個腳本一個檔案，放在 `scripts/腳本名稱.py`。
- 腳本名稱用小寫英文與底線，說出它做什麼。

### Good Example

```text
scripts/java_class_outline.py
```

### Bad Example

```text
scripts/tool/main.sh
```

## 依賴寫在檔案開頭，用 uv run 執行

### Description

- 優先只用 Python 標準函式庫。
- 需要第三方套件時，在檔案開頭用 PEP 723 的 `# /// script` 區塊宣告，不另外放 `requirements.txt`。
- 一律用 `uv run scripts/腳本名稱.py` 執行，uv 會自動安裝宣告的套件，Mac、Windows、Linux 都能用。

### Good Example

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["javalang>=0.13"]
# ///
import javalang
```

### Bad Example

```python
# 執行前請先 pip install javalang
import javalang
```

## 用命令列參數輸入，用標準輸出回傳結果

### Description

- 輸入用 `argparse` 定義的命令列參數，每個參數都有 `help` 說明。
- 結果印到標準輸出；錯誤訊息印到標準錯誤，並以非 0 的結束碼結束。

### Good Example

```python
parser.add_argument("--src", required=True, help="Java 原始碼根目錄")
if not src.is_dir():
    print(f"找不到目錄：{src}", file=sys.stderr)
    sys.exit(1)
```

### Bad Example

```python
src = "/Users/me/project/src"
if not os.path.isdir(src):
    print("error")
```

## 輸出要有上限，避免塞滿 AI 的 context

### Description

- 輸出可能很多時，提供限制數量的參數，並給預設值。
- 超過上限時，在輸出結尾說明有幾筆沒有列出。

### Good Example

```text
--max-classes 預設 30
……
（另有 112 個類別未列出，可調高 --max-classes）
```

### Bad Example

```text
把專案裡 1,000 多個類別全部印出來
```
