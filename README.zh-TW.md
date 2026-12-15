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

## 工具（36）

所有工具皆為唯讀，依 7 大 CWA 開放資料分類分組：

### 預報（9）

| 工具 | 說明 |
|------|------|
| `get_weather_forecast_36h` | 36 小時天氣預報，可依縣市與天氣要素篩選 |
| `get_township_forecast_3day` | 指定縣市的鄉鎮 3 天預報 |
| `get_township_forecast_1week` | 指定縣市的鄉鎮 1 週預報 |
| `get_all_township_forecast` | 全臺鄉鎮預報（資料量大，請以 location_name 篩選） |
| `get_tidal_forecast` | 依測站與時間範圍查詢潮汐預報 |
| `get_cold_injury_forecast_5day` | 5 天低溫傷害風險預報 |
| `get_cold_injury_forecast_72h` | 72 小時低溫傷害風險預報 |
| `get_temp_diff_forecast_5day` | 5 天日夜溫差預報 |
| `get_temp_diff_forecast_72h` | 72 小時日夜溫差預報 |

### 觀測（7）

| 工具 | 說明 |
|------|------|
| `get_weather_observation` | 目前天氣觀測（溫度、濕度、風、氣壓） |
| `get_rainfall_observation` | 自動雨量站的即時累積雨量 |
| `get_weather_observation_10min` | 每 10 分鐘更新的目前天氣觀測 |
| `get_uv_index` | 紫外線指數觀測與曝曬等級 |
| `get_ozone_observation` | 臭氧濃度觀測 |
| `get_marine_observation_48h` | 過去 48 小時海象觀測（浪高、風、海溫） |
| `get_marine_observation_30day` | 過去 30 天海象觀測 |

### 地震海嘯（5）

| 工具 | 說明 |
|------|------|
| `get_tsunami_info` | 海嘯警報與相關資訊 |
| `get_significant_earthquake` | 顯著有感地震報告（震央、深度、規模、各地震度） |
| `get_significant_earthquake_en` | 顯著地震報告（英文） |
| `get_local_earthquake` | 小區域有感地震報告（規模較小） |
| `get_local_earthquake_en` | 小區域有感地震報告（英文） |

### 氣候（5）

| 工具 | 說明 |
|------|------|
| `get_climate_observation_30day` | 過去 30 天氣候觀測（每日溫度、雨量、日照） |
| `get_daily_rainfall` | 各測站每日累積雨量 |
| `get_monthly_average` | 各測站月平均溫度、雨量等統計 |
| `get_station_info_manned` | 有人氣象站基本資料（代碼、名稱、座標、海拔） |
| `get_station_info_unmanned` | 無人自動氣象站基本資料 |

### 天氣警特報（7）

| 工具 | 說明 |
|------|------|
| `get_weather_warning_by_county` | 依縣市查詢目前生效的天氣警特報 |
| `get_weather_warning_detail` | 完整警特報內容與影響區域 |
| `get_heavy_rain_warning` | 豪雨／大豪雨特報 |
| `get_cold_warning` | 低溫特報與影響區域 |
| `get_heat_warning` | 高溫資訊與影響區域 |
| `get_typhoon_warning` | 颱風警報（內容、預測路徑、影響區域） |
| `get_tropical_cyclone_track` | 目前熱帶氣旋的路徑預報 |

### 數值預報（1）

| 工具 | 說明 |
|------|------|
| `get_heat_injury_index` | 熱傷害指數預報 |

### 天文（2）

| 工具 | 說明 |
|------|------|
| `get_sunrise_sunset` | 依縣市查詢日出、日沒與曙暮光時間 |
| `get_moonrise_moonset` | 依縣市查詢月出、月沒時間與月相 |

## 快速開始

### 安裝

```bash
pip install mcp-cwa
```

或 clone 後在本機安裝：

```bash
git clone https://github.com/asgard-ai-platform/mcp-cwa.git
cd mcp-cwa
uv venv && source .venv/bin/activate
uv pip install -e .
```

### 搭配 Claude Code 使用

```bash
claude mcp add --transport stdio cwa -e CWA_API_KEY=your-api-key -- mcp-cwa
```

### 搭配 Claude Desktop 使用

加入 `claude_desktop_config.json`：

```json
{
  "mcpServers": {
    "mcp-cwa": {
      "command": "mcp-cwa",
      "env": {
        "CWA_API_KEY": "your-api-key"
      }
    }
  }
}
```

若改從本機 clone 執行，請使用 `"command": "python3"`、`"args": ["mcp_server.py"]` 與 `"cwd": "/path/to/mcp-cwa"`。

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
