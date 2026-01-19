## Important
- 所有的回覆務必使用繁體中文

## 專案概覽
- 這是單一模組的 BMI 命令列程式，核心邏輯集中在 `app.py`。
- 主要流程：`get_user_input()` → `calculate_bmi_value()` → `get_bmi_category()` → `display_result()` → `calculate_bmi()`。
- BMI 計算以英吋轉公尺（1 inch = 0.0254 m），結果四捨五入到小數點後兩位。
- 分類標準採台灣常用區間（詳見 `get_bmi_category()`）。

## 測試與品質流程
- 測試使用 pytest，測試檔：`test_calculate_bmi_value.py`、`test_get_bmi_category.py`。
- pytest 設定在 `pytest.ini`（`-v --tb=short --strict-markers --color=yes`），警告視為錯誤。
- 覆蓋率設定在 `pyproject.toml` 的 `[tool.coverage.*]`。

## 常用指令（依 README/QUICKSTART）
- 執行程式：`python app.py`
- 執行全部測試：`pytest`
- 測試覆蓋率：`pytest --cov=app --cov-report=term-missing`
- 程式碼風格與型別：`black app.py`、`flake8 app.py`、`mypy app.py`
- 一定要使用 uv：`uv venv` 後啟用 `.venv`，再 `uv pip install -e ".[dev]"`

## 專案慣例與注意事項
- 邏輯集中於 `app.py`，新增功能請維持此模組化函式拆分方式。
- 輸入驗證與錯誤訊息使用中文，並限制合理範圍（體重 0–500kg、身高 0–100 in）。
- 入口點為 `if __name__ == "__main__": calculate_bmi()`，且 `pyproject.toml` 提供 `bmi = "app:calculate_bmi"`。