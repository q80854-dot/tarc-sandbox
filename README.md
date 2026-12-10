# TARC 練習場（tarc-sandbox）

TARC 的 Agent 在這裡練習寫程式、跑測試，也在這裡考試。
**與 Taiwan Signal、Taiwan Quant 完全無關**：沒有正式資料、沒有部署、沒有金鑰。

規則與正式專案相同：
- Agent 只能開 `tarc/` 開頭的分支，不能改 `main`。
- 合併到 `main` 仍需站主在 TARC 輸入 TOTP 批准。
- 測試指令：`python -m pytest -q`

## 內容

- `sandbox/textkit.py`：幾個小工具函式（練習與考題的起點）
- `tests/`：對應的測試
