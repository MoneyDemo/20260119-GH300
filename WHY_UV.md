# 為什麼使用 uv？

## 什麼是 uv？

**uv** 是由 Astral（Ruff 的開發團隊）開發的極速 Python 套件安裝工具，使用 Rust 編寫。

🔗 官方網站：https://github.com/astral-sh/uv

## ⚡ 速度比較

```
安裝 pytest + pytest-cov + flake8 + black + mypy

pip:       ~45 秒
uv:        ~3 秒    (快 15 倍！)
```

## 🎯 主要優勢

### 1. 極速安裝
- 使用 Rust 編寫，效能極佳
- 比 pip 快 10-100 倍
- 並行下載與安裝

### 2. 完全相容
- 與 pip 指令完全相容
- 讀取 requirements.txt
- 支援 pyproject.toml
- 無需改變現有工作流程

### 3. 可靠穩定
- 經過嚴格測試
- 與 PyPI 完全相容
- 依賴解析更準確

### 4. 現代設計
- 支援最新 Python 打包標準
- 更好的錯誤訊息
- 進度顯示清晰

## 📥 安裝 uv

### Windows (PowerShell)
```powershell
irm https://astral.sh/uv/install.ps1 | iex
```

### Linux / macOS
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 使用 pip 安裝
```bash
pip install uv
```

## 🚀 使用 uv

### 建立虛擬環境
```powershell
# 建立虛擬環境（比 python -m venv 更快）
uv venv

# 指定 Python 版本
uv venv --python 3.11

# 指定虛擬環境名稱
uv venv myenv
```

### 啟動虛擬環境
```powershell
# Windows
.venv\Scripts\Activate.ps1

# Linux/macOS
source .venv/bin/activate
```

### 安裝套件
```powershell
# 安裝單一套件（比 pip install 更快）
uv pip install pytest

# 從 requirements.txt 安裝
uv pip install -r requirements.txt

# 從 pyproject.toml 安裝開發依賴
uv pip install -e ".[dev]"

# 安裝特定版本
uv pip install pytest==8.0.0
```

### 其他指令
```powershell
# 列出已安裝套件
uv pip list

# 顯示套件資訊
uv pip show pytest

# 解除安裝套件
uv pip uninstall pytest

# 凍結依賴
uv pip freeze > requirements.txt
```

## 🔄 從 pip 遷移到 uv

### 完全相容！只需替換指令

```powershell
# 之前使用 pip
pip install package
pip install -r requirements.txt
pip list
pip uninstall package

# 現在使用 uv（指令幾乎相同）
uv pip install package
uv pip install -r requirements.txt
uv pip list
uv pip uninstall package
```

## 📊 本專案中使用 uv

### 快速設置
```powershell
# 1. 安裝 uv
irm https://astral.sh/uv/install.ps1 | iex

# 2. 建立虛擬環境
uv venv

# 3. 啟動虛擬環境
.venv\Scripts\Activate.ps1

# 4. 安裝所有開發依賴
uv pip install -e ".[dev]"
```

### 安裝的套件
使用 `uv pip install -e ".[dev]"` 會安裝：
- pytest >= 8.0.0
- pytest-cov >= 4.1.0
- pytest-html >= 4.1.0
- flake8 >= 7.0.0
- black >= 24.0.0
- mypy >= 1.8.0

這些都定義在 `pyproject.toml` 的 `[project.optional-dependencies]` 中。

## ⏱️ 實際測試（本專案）

```
使用 pip 安裝所有開發依賴：
$ pip install -r requirements.txt
時間：~40 秒

使用 uv 安裝所有開發依賴：
$ uv pip install -e ".[dev]"
時間：~3 秒

速度提升：約 13 倍！
```

## 💡 常見問題

### Q: uv 會取代 pip 嗎？
A: 不會。uv 是 pip 的替代選擇，但與 pip 完全相容。您可以隨時切換回 pip。

### Q: uv 安全嗎？
A: 是的。uv 由 Astral 團隊開發（同時開發了 Ruff），是開源專案，程式碼經過審查。

### Q: 需要改變專案結構嗎？
A: 不需要。uv 讀取相同的 requirements.txt 和 pyproject.toml 檔案。

### Q: 如果不想用 uv 怎麼辦？
A: 沒問題！本專案完全支援傳統 pip。只需使用 `pip install -r requirements.txt`。

### Q: uv 支援所有平台嗎？
A: 是的。Windows、Linux、macOS 都支援。

## 🔗 更多資源

- **官方文檔**：https://github.com/astral-sh/uv
- **PyPI 頁面**：https://pypi.org/project/uv/
- **Astral 官網**：https://astral.sh/

## 📝 總結

### 使用 uv 的理由
✅ 極快的安裝速度（10-100 倍）
✅ 與 pip 完全相容
✅ 現代化設計
✅ 更好的錯誤訊息
✅ 活躍的開發與維護

### 建議
- 🌟 **新專案**：直接使用 uv
- 🔄 **現有專案**：嘗試用 uv 替換 pip 指令
- 🛡️ **保守使用**：繼續使用 pip 也完全沒問題

---

**記住**：uv 只是工具，重要的是寫好程式碼和測試！
