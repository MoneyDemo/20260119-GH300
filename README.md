# BMI 計算程式

[![Python Version](https://img.shields.io/badge/python-3.6%2B-blue)](https://www.python.org/)
[![Testing Framework](https://img.shields.io/badge/testing-pytest-green)](https://pytest.org/)
[![Code Style](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

一個簡單但完整的 BMI（身體質量指數）計算程式，使用 Python 開發，包含完整的單元測試。

## 📋 目錄

- [專案簡介](#專案簡介)
- [功能特色](#功能特色)
- [系統需求](#系統需求)
- [快速開始](#快速開始)
- [安裝說明](#安裝說明)
- [使用方法](#使用方法)
- [執行測試](#執行測試)
- [專案結構](#專案結構)
- [檔案說明](#檔案說明)
- [BMI 分類標準](#bmi-分類標準)
- [開發與貢獻](#開發與貢獻)

## 🚀 快速開始

**如果您想立即開始，請查看 [QUICKSTART.md](QUICKSTART.md)**

## 📖 專案簡介

本專案提供一個互動式的 BMI 計算工具，使用者輸入體重（公斤）和身高（英吋）後，程式會計算 BMI 值並顯示對應的健康分類。

BMI 計算公式：`BMI = 體重(kg) / 身高(m)²`

## ✨ 功能特色

- ✅ 簡潔的命令列互動介面
- ✅ 精確的 BMI 計算（支援小數輸入）
- ✅ 符合台灣標準的 BMI 分類
- ✅ 完整的單元測試覆蓋率
- ✅ 遵循 PEP 8 程式碼風格
- ✅ 模組化設計，易於維護與擴展

## 💻 系統需求

- Python 3.6 或更高版本
- pip（Python 套件管理工具）

## 🚀 安裝說明

### 方法一：使用 uv（推薦 - 最快速）

[uv](https://github.com/astral-sh/uv) 是一個極快的 Python 套件安裝工具。

#### 安裝 uv

```powershell
# Windows (PowerShell)
irm https://astral.sh/uv/install.ps1 | iex

# Linux/Mac
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### 建立虛擬環境並安裝套件

```powershell
# 建立虛擬環境
uv venv

# 啟動虛擬環境（Windows PowerShell）
.venv\Scripts\Activate.ps1

# 啟動虛擬環境（Linux/Mac）
source .venv/bin/activate

# 安裝開發依賴（包含 pytest 等測試工具）
uv pip install -e ".[dev]"
```

### 方法二：使用傳統 pip

```powershell
# 建立虛擬環境
python -m venv venv

# 啟動虛擬環境（Windows PowerShell）
.\venv\Scripts\Activate.ps1

# 啟動虛擬環境（Windows CMD）
.\venv\Scripts\activate.bat

# 啟動虛擬環境（Linux/Mac）
source venv/bin/activate

# 安裝相依套件
pip install -r requirements.txt
```

## 📝 使用方法

### 執行 BMI 計算程式

```powershell
python app.py
```

### 使用範例

```
Enter your weight in kilograms: 70
Enter your height in inches: 67
Your BMI is: 24.42
Your BMI category is: 過重
```

## 🧪 執行測試

本專案使用 **pytest** 作為測試框架，提供 30 個完整的單元測試。

### 執行所有測試

```powershell
pytest
```

### 執行測試並顯示詳細資訊

```powershell
pytest -v
```

### 執行測試並顯示測試覆蓋率

```powershell
pytest --cov=app --cov-report=term-missing
```

### 執行特定測試檔案

```powershell
# 只測試 calculate_bmi_value 函數
pytest test_calculate_bmi_value.py -v

# 只測試 get_bmi_category 函數
pytest test_get_bmi_category.py -v
```

### 執行特定測試案例

```powershell
pytest test_calculate_bmi_value.py::test_normal_bmi_calculation -v
```

### 產生 HTML 測試報告

```powershell
pytest --html=report.html --self-contained-html
```

**詳細的測試說明請參考：[README_測試說明.md](README_測試說明.md)**

## 📁 專案結構

```
Demo0119/
│
├── app.py                          # 主程式
│   ├── get_user_input()           # 取得使用者輸入
│   ├── calculate_bmi_value()      # 計算 BMI 值
│   ├── get_bmi_category()         # 判斷 BMI 分類
│   ├── display_result()           # 顯示結果
│   └── calculate_bmi()            # 主要協調函數
│
├── test_calculate_bmi_value.py    # calculate_bmi_value 的單元測試
│                                  # (10 個測試案例)
│
├── test_get_bmi_category.py       # get_bmi_category 的單元測試
│                                  # (20 個測試案例)
│
├── pyproject.toml                 # 專案配置檔（使用現代 Python 標準）
├── requirements.txt               # Python 相依套件清單（傳統方式）
├── pytest.ini                     # Pytest 配置檔
├── .coveragerc                    # 測試覆蓋率配置
├── .gitignore                     # Git 忽略檔案清單
├── .python-version                # Python 版本指定
├── README.md                      # 專案說明文件（本文件）
├── README_測試說明.md              # 詳細測試執行說明
├── QUICKSTART.md                  # 快速開始指南
└── TODO.md                        # 專案待辦事項與檢查清單
```

## 📄 檔案說明

### 主要程式檔案
- **app.py**：主程式，包含所有 BMI 計算相關函數

### 測試檔案
- **test_calculate_bmi_value.py**：測試 BMI 值計算函數（10 個測試案例）
- **test_get_bmi_category.py**：測試 BMI 分類函數（20 個測試案例）

### 配置檔案
- **pyproject.toml**：現代 Python 專案配置，包含專案元數據、依賴管理、工具配置
- **requirements.txt**：傳統的 pip 相依套件清單
- **pytest.ini**：pytest 測試框架的配置
- **.coveragerc**：測試覆蓋率工具的配置
- **.gitignore**：Git 版本控制的忽略清單
- **.python-version**：指定 Python 版本

### 文檔檔案
- **README.md**：主要專案說明文件（本文件）
- **README_測試說明.md**：詳細的測試執行指南
- **QUICKSTART.md**：5 分鐘快速開始指南
- **TODO.md**：專案完成度檢查清單與擴展建議

## 📊 BMI 分類標準

本程式使用台灣衛生福利部建議的 BMI 分類標準：

| BMI 範圍 | 分類 | 健康風險 |
|---------|------|---------|
| < 18.5 | 體重過輕 | 可能營養不良 |
| 18.5 ~ 24.0 | 正常範圍 | 健康體重 |
| 24.0 ~ 27.0 | 過重 | 輕度健康風險 |
| 27.0 ~ 30.0 | 輕度肥胖 | 中度健康風險 |
| 30.0 ~ 35.0 | 中度肥胖 | 高度健康風險 |
| ≥ 35.0 | 重度肥胖 | 極高健康風險 |

**注意：** BMI 僅供參考，實際健康狀況請諮詢專業醫療人員。

## 🛠️ 開發與貢獻

### 程式碼風格

本專案遵循 PEP 8 程式碼風格指南：

```powershell
# 檢查程式碼風格
flake8 app.py

# 自動格式化程式碼
black app.py
```

### 型別檢查

```powershell
# 使用 mypy 進行型別檢查
mypy app.py
```

### 測試原則

所有測試案例都遵循 **3A 原則**：

1. **Arrange（準備）**：準備測試資料和預期結果
2. **Act（執行）**：執行要測試的函數
3. **Assert（驗證）**：驗證實際結果與預期結果是否一致

### 新增功能

1. 在 `app.py` 中實作新功能
2. 在對應的測試檔案中新增測試案例
3. 執行所有測試確保沒有破壞現有功能
4. 更新文件說明

## 📄 授權

本專案為教學範例，可自由使用與修改。

## 👥 聯絡資訊

如有問題或建議，歡迎提出 Issue 或 Pull Request。

---

**最後更新：2026-01-19**
