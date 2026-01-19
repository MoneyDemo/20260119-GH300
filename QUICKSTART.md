# BMI 計算程式 - 快速開始指南

## 🚀 快速開始（5 分鐘設置）

### 步驟 1：安裝 uv（推薦）

```powershell
# Windows PowerShell
irm https://astral.sh/uv/install.ps1 | iex
```

### 步驟 2：設置專案

```powershell
# 進入專案目錄
cd Demo0119

# 建立虛擬環境
uv venv

# 啟動虛擬環境
.venv\Scripts\Activate.ps1

# 安裝所有開發依賴（包含 pytest）
uv pip install -e ".[dev]"
```

### 步驟 3：執行程式

```powershell
python app.py
```

### 步驟 4：執行測試

```powershell
# 執行所有測試
pytest

# 執行測試並查看覆蓋率
pytest --cov=app --cov-report=term-missing

# 產生 HTML 測試報告
pytest --html=report.html --self-contained-html
```

## 📝 常用指令

### 執行程式
```powershell
python app.py
```

### 測試相關
```powershell
# 所有測試
pytest -v

# 特定測試檔案
pytest test_calculate_bmi_value.py -v
pytest test_get_bmi_category.py -v

# 查看覆蓋率
pytest --cov=app --cov-report=html
```

### 程式碼品質
```powershell
# 程式碼風格檢查
flake8 app.py

# 自動格式化程式碼
black app.py

# 型別檢查
mypy app.py
```

## 🔧 使用傳統 pip（如果不想使用 uv）

```powershell
# 建立虛擬環境
python -m venv venv

# 啟動虛擬環境
.\venv\Scripts\Activate.ps1

# 安裝套件
pip install -r requirements.txt

# 執行程式和測試
python app.py
pytest -v
```

## ⚡ uv 的優勢

- **快速**：比 pip 快 10-100 倍
- **可靠**：使用 Rust 編寫，穩定性高
- **簡單**：與 pip 指令完全相容
- **現代**：支援最新的 Python 打包標準

## 📚 更多資訊

- 詳細說明：[README.md](README.md)
- 測試指南：[README_測試說明.md](README_測試說明.md)
- uv 文檔：https://github.com/astral-sh/uv
