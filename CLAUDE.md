# CLAUDE.md

## 專案概覽
mcp-cwa 是中央氣象署（CWA）Open Data API 的 MCP Server，提供 36 個查詢工具，涵蓋 7 個氣象資料分類。

## 架構
- **認證模式**: Mode A（Query parameter auth）
- **HTTP 方法**: 全部 GET
- **入口**: `mcp_server.py`（stdio transport）
- **單例**: `app.py`（FastMCP）

## 目錄結構
```
config/settings.py    — API key、80 個 endpoint、URL builder、鄉鎮 mapping
tools/base_tool.py    — api_get() 共用 HTTP 邏輯
tools/forecast_tools.py     — 9 tools（預報）
tools/observation_tools.py  — 7 tools（觀測）
tools/earthquake_tools.py   — 5 tools（地震）
tools/climate_tools.py      — 5 tools（氣候）
tools/warning_tools.py      — 7 tools（警特報）
tools/numerical_tools.py    — 1 tool（數值預報）
tools/astronomy_tools.py    — 2 tools（天文）
```

## 常用命令
```bash
# 測試連線
CWA_API_KEY=xxx python scripts/auth/test_connection.py

# E2E 測試（需要真實 API key）
CWA_API_KEY=xxx python tests/test_all_tools.py

# 啟動 server
CWA_API_KEY=xxx python mcp_server.py

# 檢視資料結構
CWA_API_KEY=xxx python scripts/auth/inspect_data_structure.py F-C0032-001
```

## 環境變數
- `CWA_API_KEY` — CWA Open Data 授權碼（必要）

## 重要規則
- 所有 tool 都是 read-only（`readOnlyHint=True`）
- 所有 tool 都是同步 `def`，不是 `async def`
- 參數用 `pydantic.Field(description=...)`
- 不 raise exception，回傳 `{"error": msg, "code": N}`
- `timeout=60` on all requests
