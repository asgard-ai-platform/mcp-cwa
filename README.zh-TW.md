# mcp-cwa

[![PyPI version](https://img.shields.io/pypi/v/mcp-cwa)](https://pypi.org/project/mcp-cwa/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-cwa)](https://pypi.org/project/mcp-cwa/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub release](https://img.shields.io/github/v/release/asgard-ai-platform/mcp-cwa)](https://github.com/asgard-ai-platform/mcp-cwa/releases)
[![Publish to PyPI](https://github.com/asgard-ai-platform/mcp-cwa/actions/workflows/publish.yml/badge.svg)](https://github.com/asgard-ai-platform/mcp-cwa/actions/workflows/publish.yml)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

中央氣象署（CWA）開放資料平臺 MCP Server。提供 36 個唯讀查詢工具，涵蓋 7 大氣象資料分類，供 Claude 等 AI Agent 使用。

[English](README.md)

[Asgard AI Platform](https://github.com/asgard-ai-platform) 開源生態系的一部分。

## 功能特色

- **36 個工具** 覆蓋所有主要 CWA 開放資料類別
- **80 個 API 端點** 透過智慧分組存取（例如 44 個鄉鎮預報 → 2 個帶縣市參數的工具）
- **22 縣市對應表** 可查詢鄉鎮級天氣預報
- 所有工具皆為唯讀（`readOnlyHint=True`）

## 資料分類

| 分類 | 工具數 | 說明 |
|------|--------|------|
| 預報 | 9 | 36小時、3天、1週天氣預報；鄉鎮預報；潮汐；低溫傷害；溫差 |
| 觀測 | 7 | 氣象站、雨量、10分鐘觀測、紫外線指數、臭氧、海象 |
| 地震海嘯 | 5 | 海嘯資訊、顯著/小區域有感地震報告（中/英） |
| 氣候 | 5 | 30天觀測、日雨量、月平均、測站資訊 |
| 天氣警特報 | 7 | 依縣市警特報、豪大雨、低溫、高溫、颱風、熱帶氣旋 |
| 數值預報 | 1 | 熱傷害指數 |
| 天文 | 2 | 日出日沒、月出月沒 |

## 快速開始

### 從 PyPI 安裝

```bash
pip install mcp-cwa
```

### 或 clone 並本地安裝

```bash
git clone https://github.com/asgard-ai-platform/mcp-cwa.git
cd mcp-cwa
uv venv && source .venv/bin/activate
uv pip install -e .
```

### Claude Desktop / Claude Code

將以下設定加入 MCP 設定檔：

```json
{
  "mcpServers": {
    "mcp-cwa": {
      "command": "python3",
      "args": ["mcp_server.py"],
      "cwd": "/path/to/mcp-cwa",
      "env": {
        "CWA_API_KEY": "CWA-你的授權碼"
      }
    }
  }
}
```

### 取得 API Key

1. 至[中央氣象署開放資料平臺](https://opendata.cwa.gov.tw/)註冊會員
2. 註冊後於會員頁面取得授權碼

### 環境變數

| 變數 | 必要 | 說明 |
|------|------|------|
| `CWA_API_KEY` | 是 | CWA 開放資料 API 授權碼 |

## 使用範例

```
使用者: 臺北市現在天氣如何？
Agent: [呼叫 get_weather_observation(county_name="臺北市")]

使用者: 最近有地震嗎？
Agent: [呼叫 get_significant_earthquake(limit=3)]

使用者: 明天高雄日出時間？
Agent: [呼叫 get_sunrise_sunset(county_name="高雄市", date="2025-04-16")]

使用者: 基隆市未來三天天氣？
Agent: [呼叫 get_township_forecast_3day(county="基隆市")]
```

## 開發

```bash
# 安裝相依套件
uv venv && source .venv/bin/activate
uv pip install -e .

# 執行端對端測試（需真實 API key）
CWA_API_KEY=CWA-xxx python3 tests/test_all_tools.py
```

## API 參考

所有工具皆查詢 CWA Open Data API：`https://opendata.cwa.gov.tw/api/v1/rest/datastore/{dataset_id}`

完整端點清單請參閱 [_spec/api-tools-list.md](_spec/api-tools-list.md)。

## 授權

MIT — 詳見 [LICENSE](LICENSE)
