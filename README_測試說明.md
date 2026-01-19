# BMI 計算程式單元測試說明文件（Pytest 版本）

## 目錄
1. [測試檔案說明](#測試檔案說明)
2. [測試環境需求](#測試環境需求)
3. [測試結構說明](#測試結構說明)
4. [執行測試的方法](#執行測試的方法)
5. [測試涵蓋範圍](#測試涵蓋範圍)
6. [測試案例說明](#測試案例說明)
7. [進階測試功能](#進階測試功能)

---

## 測試檔案說明

本專案包含兩個獨立的單元測試檔案，使用 **pytest** 測試框架：

1. **test_calculate_bmi_value.py**
   - 測試目標：`calculate_bmi_value()` 函數
   - 功能：驗證 BMI 值計算的正確性
   - 測試案例數：10 個

2. **test_get_bmi_category.py**
   - 測試目標：`get_bmi_category()` 函數
   - 功能：驗證 BMI 分類判斷的正確性
   - 測試案例數：20 個

---

## 測試環境需求

### Python 版本
- Python 3.6 或以上版本

### 所需模組

#### 使用 uv 安裝（推薦）

```powershell
# 建立虛擬環境
uv venv

# 啟動虛擬環境（Windows）
.venv\Scripts\Activate.ps1

# 安裝開發依賴
uv pip install -e ".[dev]"
```

#### 使用傳統 pip 安裝

```powershell
pip install -r requirements.txt
```

安裝的套件包含：
- pytest >= 8.0.0（測試框架）
- pytest-cov >= 4.1.0（測試覆蓋率）
- pytest-html >= 4.1.0（HTML 測試報告）
- flake8 >= 7.0.0（程式碼檢查）
- black >= 24.0.0（程式碼格式化）
- mypy >= 1.8.0（型別檢查）

### 檔案結構
```
Demo0119/
├── app.py                          # 主程式
├── test_calculate_bmi_value.py     # calculate_bmi_value 函數的測試
├── test_get_bmi_category.py        # get_bmi_category 函數的測試
├── requirements.txt                # 相依套件清單
├── README.md                       # 主要說明文件
└── README_測試說明.md               # 本說明文件
```

---

## 測試結構說明

### 3A 原則
所有測試案例都遵循完整的 3A 測試原則：

1. **Arrange（準備）**
   - 準備測試所需的資料
   - 設定預期結果
   - 包含清楚的註解說明

2. **Act（執行）**
   - 呼叫要測試的函數
   - 取得實際執行結果

3. **Assert（驗證）**
   - 使用 pytest 的 assert 語句
   - 比對實際結果與預期結果
   - 確保測試通過的條件明確

### 測試函數命名規則
- 每個測試函數名稱都以 `test_` 開頭
- 函數名稱清楚描述測試的情境
- 中文文檔字串說明測試目的

### Pytest vs Unittest 的差異

本專案已從 unittest 轉換為 pytest，主要差異：

| 特性 | unittest | pytest |
|-----|----------|--------|
| 測試類別 | 需要繼承 TestCase | 不需要類別 |
| 斷言方式 | self.assertEqual() | assert == |
| 執行方式 | python -m unittest | pytest |
| 測試發現 | 需要明確指定 | 自動發現 |
| 輸出格式 | 較簡潔 | 更詳細友善 |

---

## 執行測試的方法

### 方法一：執行所有測試（最推薦）

```powershell
# 執行所有測試檔案
pytest

# 執行所有測試並顯示詳細資訊
pytest -v

# 執行所有測試並顯示更詳細的輸出
pytest -vv
```

### 方法二：執行單一測試檔案

```powershell
# 執行 calculate_bmi_value 測試
pytest test_calculate_bmi_value.py -v

# 執行 get_bmi_category 測試
pytest test_get_bmi_category.py -v
```

### 方法三：執行特定測試函數

```powershell
# 執行 calculate_bmi_value 的特定測試
pytest test_calculate_bmi_value.py::test_normal_bmi_calculation -v

# 執行 get_bmi_category 的特定測試
pytest test_get_bmi_category.py::test_normal_lower_boundary -v
```

### 方法四：使用關鍵字過濾測試

```powershell
# 執行所有包含 "boundary" 的測試
pytest -k "boundary" -v

# 執行所有包含 "normal" 的測試
pytest -k "normal" -v

# 執行所有包含 "obesity" 的測試
pytest -k "obesity" -v
```

### 方法五：顯示測試進度

```powershell
# 顯示每個測試的執行時間
pytest -v --durations=10

# 即時顯示測試輸出
pytest -v -s
```

---

## 獲得完整測試結果的指令

### 最佳建議：執行所有測試並顯示詳細資訊

```powershell
pytest -v
```

### 執行測試並顯示覆蓋率報告

```powershell
# 顯示測試覆蓋率
pytest --cov=app

# 顯示測試覆蓋率及未覆蓋的程式碼行數
pytest --cov=app --cov-report=term-missing

# 產生 HTML 格式的覆蓋率報告
pytest --cov=app --cov-report=html

# 產生 HTML 格式的測試報告
pytest --html=report.html --self-contained-html
```

### 參數說明

- `-v` 或 `--verbose`：詳細模式，顯示每個測試的名稱和結果
- `-vv`：更詳細的模式，顯示更多資訊
- `-s`：顯示 print 輸出
- `-x`：遇到第一個失敗就停止
- `--tb=short`：簡短的錯誤追蹤
- `--tb=long`：詳細的錯誤追蹤
- `-k EXPRESSION`：只執行符合關鍵字的測試
- `--durations=N`：顯示最慢的 N 個測試
- `--cov=MODULE`：測試覆蓋率分析
- `--html=FILE`：產生 HTML 測試報告

### 預期輸出格式

```
========================= test session starts =========================
platform win32 -- Python 3.x.x, pytest-8.x.x
collected 30 items

test_calculate_bmi_value.py::test_normal_bmi_calculation PASSED    [  3%]
test_calculate_bmi_value.py::test_underweight_bmi_calculation PASSED [  6%]
test_calculate_bmi_value.py::test_overweight_bmi_calculation PASSED [  10%]
...
test_get_bmi_category.py::test_underweight_lower_boundary PASSED   [ 93%]
test_get_bmi_category.py::test_exact_boundary_24 PASSED            [100%]

========================== 30 passed in 0.XXs ==========================
```

### 產生測試報告

#### 方法一：輸出到文字檔案

```powershell
pytest -v > test_report.txt 2>&1
```

#### 方法二：產生 HTML 報告（需先安裝 pytest-html）

```powershell
# 安裝 pytest-html
pip install pytest-html

# 產生 HTML 報告
pytest --html=test_report.html --self-contained-html
```

#### 方法三：產生 JUnit XML 報告

```powershell
pytest --junitxml=test_report.xml
```

#### 方法四：同時顯示在螢幕和儲存到檔案

```powershell
pytest -v | Tee-Object -FilePath test_report.txt
```

---

## 測試涵蓋範圍

### test_calculate_bmi_value.py 測試涵蓋範圍

| 測試案例 | 測試目的 | 測試資料 | 預期 BMI |
|---------|---------|---------|----------|
| test_normal_bmi_calculation | 正常 BMI 計算 | 70kg, 67 英吋 | 24.42 |
| test_underweight_bmi_calculation | 體重過輕計算 | 50kg, 70 英吋 | 15.87 |
| test_overweight_bmi_calculation | 過重計算 | 85kg, 65 英吋 | 31.35 |
| test_height_conversion_accuracy | 英吋轉換精確度 | 60kg, 60 英吋 | 25.83 |
| test_low_weight_low_height | 低體重低身高 | 45kg, 60 英吋 | 19.37 |
| test_high_weight_high_height | 高體重高身高 | 100kg, 75 英吋 | 27.78 |
| test_decimal_weight_and_height | 小數體重身高 | 72.5kg, 68.5 英吋 | 23.95 |
| test_bmi_returns_positive_value | BMI 為正數 | 65kg, 66 英吋 | > 0 |
| test_bmi_calculation_with_very_tall_person | 極高身高 | 90kg, 80 英吋 | 24.65 |
| test_bmi_calculation_with_very_short_person | 極低身高 | 55kg, 58 英吋 | 25.44 |

### test_get_bmi_category.py 測試涵蓋範圍

| 測試案例 | 測試目的 | BMI 值 | 預期分類 |
|---------|---------|--------|---------|
| test_underweight_lower_boundary | 體重過輕下邊界 | 15.0 | 體重過輕 |
| test_underweight_upper_boundary | 體重過輕上邊界 | 18.4 | 體重過輕 |
| test_normal_lower_boundary | 正常下邊界 | 18.5 | 正常範圍 |
| test_normal_middle_value | 正常中間值 | 21.0 | 正常範圍 |
| test_normal_upper_boundary | 正常上邊界 | 23.9 | 正常範圍 |
| test_overweight_lower_boundary | 過重下邊界 | 24.0 | 過重 |
| test_overweight_upper_boundary | 過重上邊界 | 26.9 | 過重 |
| test_mild_obesity_lower_boundary | 輕度肥胖下邊界 | 27.0 | 輕度肥胖 |
| test_mild_obesity_upper_boundary | 輕度肥胖上邊界 | 29.9 | 輕度肥胖 |
| test_moderate_obesity_lower_boundary | 中度肥胖下邊界 | 30.0 | 中度肥胖 |
| test_moderate_obesity_upper_boundary | 中度肥胖上邊界 | 34.9 | 中度肥胖 |
| test_severe_obesity_lower_boundary | 重度肥胖下邊界 | 35.0 | 重度肥胖 |
| test_severe_obesity_high_value | 重度肥胖高值 | 40.0 | 重度肥胖 |
| test_very_low_bmi | 極低 BMI | 10.0 | 體重過輕 |
| test_very_high_bmi | 極高 BMI | 50.0 | 重度肥胖 |
| test_decimal_bmi_in_normal_range | 正常範圍小數 | 22.5 | 正常範圍 |
| test_decimal_bmi_in_overweight_range | 過重範圍小數 | 25.5 | 過重 |
| test_decimal_bmi_in_mild_obesity_range | 輕度肥胖範圍小數 | 28.3 | 輕度肥胖 |
| test_decimal_bmi_in_moderate_obesity_range | 中度肥胖範圍小數 | 32.7 | 中度肥胖 |
| test_exact_boundary_24 | 邊界值 24.0 | 24.0 | 過重 |

---

## 測試案例說明

### calculate_bmi_value 函數測試重點

1. **正確性驗證**
   - 驗證 BMI 計算公式的正確性
   - 驗證英吋到公尺的轉換精確度（1 英吋 = 0.0254 公尺）

2. **邊界條件測試**
   - 極低/極高體重和身高
   - 小數值的處理

3. **數值屬性驗證**
   - 確保 BMI 值為正數

### get_bmi_category 函數測試重點

1. **分類邊界測試**
   - 每個分類的上下邊界值
   - 確保邊界值歸類正確

2. **全範圍覆蓋**
   - 體重過輕（< 18.5）
   - 正常範圍（18.5 ~ 24）
   - 過重（24 ~ 27）
   - 輕度肥胖（27 ~ 30）
   - 中度肥胖（30 ~ 35）
   - 重度肥胖（≥ 35）

3. **極端值測試**
   - 極低 BMI（10.0）
   - 極高 BMI（50.0）

4. **小數處理**
   - 各分類範圍內的小數值

---

## 進階測試功能

### 1. 平行執行測試（加速測試）

```powershell
# 安裝 pytest-xdist
pip install pytest-xdist

# 使用多個 CPU 核心執行測試
pytest -n auto

# 使用指定數量的 CPU 核心
pytest -n 4
```

### 2. 重新執行失敗的測試

```powershell
# 第一次執行所有測試
pytest

# 只重新執行失敗的測試
pytest --lf

# 先執行失敗的測試，再執行其他測試
pytest --ff
```

### 3. 測試標記（Markers）

可以在測試函數上加上標記，方便分類執行：

```python
import pytest

@pytest.mark.slow
def test_complex_calculation():
    # 測試程式碼
    pass

@pytest.mark.fast
def test_simple_calculation():
    # 測試程式碼
    pass
```

執行特定標記的測試：

```powershell
# 只執行快速測試
pytest -m fast

# 只執行慢速測試
pytest -m slow

# 排除慢速測試
pytest -m "not slow"
```

### 4. 參數化測試

使用 `@pytest.mark.parametrize` 減少重複程式碼：

```python
import pytest

@pytest.mark.parametrize("bmi,expected", [
    (15.0, "體重過輕"),
    (20.0, "正常範圍"),
    (25.0, "過重"),
    (28.0, "輕度肥胖"),
])
def test_bmi_categories(bmi, expected):
    assert get_bmi_category(bmi) == expected
```

### 5. 測試覆蓋率配置

創建 `.coveragerc` 檔案來配置覆蓋率：

```ini
[run]
source = .
omit = 
    */tests/*
    */venv/*

[report]
precision = 2
show_missing = True
```

### 6. Pytest 配置檔案

創建 `pytest.ini` 檔案來配置 pytest：

```ini
[pytest]
# 最小 Python 版本
minversion = 6.0

# 測試檔案搜尋模式
python_files = test_*.py

# 測試函數搜尋模式
python_functions = test_*

# 輸出選項
addopts = 
    -v
    --tb=short
    --strict-markers

# 測試路徑
testpaths = .

# 自訂標記
markers =
    slow: 標記為慢速測試
    fast: 標記為快速測試
```

---

## 疑難排解

### 問題：找不到 app 模組

**錯誤訊息：**
```
ModuleNotFoundError: No module named 'app'
```

**解決方法：**
確保測試檔案與 `app.py` 在同一目錄下執行測試。

### 問題：pytest 指令找不到

**錯誤訊息：**
```
pytest : 無法辨識 'pytest' 詞彙
```

**解決方法：**
```powershell
# 確認 pytest 已安裝
pip install pytest

# 或使用 Python 模組方式執行
python -m pytest
```

### 問題：測試失敗

**處理步驟：**
1. 使用 `-vv` 參數查看詳細錯誤訊息
2. 檢查 `app.py` 中的函數實作是否正確
3. 確認測試資料和預期結果是否合理
4. 使用 `-s` 參數查看 print 輸出

```powershell
pytest -vv -s test_calculate_bmi_value.py::test_normal_bmi_calculation
```

### 問題：無法產生覆蓋率報告

**解決方法：**
```powershell
# 安裝 pytest-cov
pip install pytest-cov

# 確認安裝成功
pytest --version
```

---

## 持續整合（CI）範例

### GitHub Actions 配置

創建 `.github/workflows/tests.yml`：

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.9'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        pytest -v --cov=app --cov-report=xml
    
    - name: Upload coverage
      uses: codecov/codecov-action@v2
```

---

## 總結

本測試套件提供了完整的單元測試，使用 **pytest** 框架涵蓋 `calculate_bmi_value` 和 `get_bmi_category` 兩個函數的各種情境。每個測試案例都嚴格遵循 3A 原則，確保測試的可讀性和可維護性。

### 快速開始指令

```powershell
# 安裝相依套件
pip install -r requirements.txt

# 執行所有測試並顯示詳細結果
pytest -v

# 執行測試並顯示覆蓋率
pytest --cov=app --cov-report=term-missing

# 產生 HTML 測試報告
pytest --html=report.html --self-contained-html
```

### Pytest 優勢

相比於 unittest，pytest 提供：
- ✅ 更簡潔的語法（不需要類別）
- ✅ 更友善的錯誤訊息
- ✅ 豐富的插件生態系統
- ✅ 更強大的測試發現機制
- ✅ 參數化測試支援
- ✅ 內建的測試覆蓋率工具

如有任何問題，請參考本文件的相關章節或檢查測試檔案中的註解說明。

---

**最後更新：2026-01-19**
