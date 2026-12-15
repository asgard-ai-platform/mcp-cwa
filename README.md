# MCP CWA

[![PyPI version](https://img.shields.io/pypi/v/mcp-cwa)](https://pypi.org/project/mcp-cwa/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-cwa)](https://pypi.org/project/mcp-cwa/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub release](https://img.shields.io/github/v/release/asgard-ai-platform/mcp-cwa)](https://github.com/asgard-ai-platform/mcp-cwa/releases)
[![Publish to PyPI](https://github.com/asgard-ai-platform/mcp-cwa/actions/workflows/publish.yml/badge.svg)](https://github.com/asgard-ai-platform/mcp-cwa/actions/workflows/publish.yml)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-cwa)](https://github.com/asgard-ai-platform/mcp-cwa/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-cwa)](https://github.com/asgard-ai-platform/mcp-cwa/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-cwa)](https://github.com/asgard-ai-platform/mcp-cwa/commits/main)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

MCP server for CWA (中央氣象署, Central Weather Administration) Open Data API. Provides 36 read-only tools across 7 weather data categories for AI agents such as Claude.

[繁體中文](README.zh-TW.md)

Part of the [Asgard AI Platform](https://github.com/asgard-ai-platform) open-source ecosystem.

## What This Does

- **36 tools** covering all major CWA Open Data categories
- **80 API endpoints** accessible via intelligent tool grouping (e.g. 44 township forecasts → 2 tools with county parameter)
- **22 county mapping** for township-level weather forecasts
- All tools are read-only with `readOnlyHint=True` annotations

## Tools (36)

All tools are read-only. Grouped into 7 CWA Open Data categories:

### Forecast (預報) (9)

| Tool | Description |
|------|-------------|
| `get_weather_forecast_36h` | 36-hour weather forecast, filterable by county and weather element |
| `get_township_forecast_3day` | 3-day township forecast for a given county |
| `get_township_forecast_1week` | 1-week township forecast for a given county |
| `get_all_township_forecast` | Nationwide township forecast (large; filter with location_name) |
| `get_tidal_forecast` | Tidal forecast by station and time range |
| `get_cold_injury_forecast_5day` | 5-day cold injury risk forecast |
| `get_cold_injury_forecast_72h` | 72-hour cold injury risk forecast |
| `get_temp_diff_forecast_5day` | 5-day day-night temperature difference forecast |
| `get_temp_diff_forecast_72h` | 72-hour day-night temperature difference forecast |

### Observation (觀測) (7)

| Tool | Description |
|------|-------------|
| `get_weather_observation` | Current weather observations (temperature, humidity, wind, pressure) |
| `get_rainfall_observation` | Real-time accumulated rainfall from automatic rain gauges |
| `get_weather_observation_10min` | Current weather observations at 10-minute intervals |
| `get_uv_index` | UV index observations and exposure levels |
| `get_ozone_observation` | Ozone concentration observations |
| `get_marine_observation_48h` | Marine observations of the last 48 hours (wave height, wind, sea temperature) |
| `get_marine_observation_30day` | Marine observations of the last 30 days |

### Earthquake (地震海嘯) (5)

| Tool | Description |
|------|-------------|
| `get_tsunami_info` | Tsunami warnings and related information |
| `get_significant_earthquake` | Significant felt earthquake reports (epicenter, depth, magnitude, intensity by area) |
| `get_significant_earthquake_en` | Significant earthquake reports in English |
| `get_local_earthquake` | Local felt earthquake reports (smaller magnitude) |
| `get_local_earthquake_en` | Local felt earthquake reports in English |

### Climate (氣候) (5)

| Tool | Description |
|------|-------------|
| `get_climate_observation_30day` | Climate observations of the last 30 days (daily temperature, rainfall, sunshine) |
| `get_daily_rainfall` | Daily accumulated rainfall per station |
| `get_monthly_average` | Monthly average temperature, rainfall and other statistics per station |
| `get_station_info_manned` | Basic info of manned weather stations (ID, name, coordinates, elevation) |
| `get_station_info_unmanned` | Basic info of unmanned automatic weather stations |

### Warning (天氣警特報) (7)

| Tool | Description |
|------|-------------|
| `get_weather_warning_by_county` | Weather warnings currently in effect, by county |
| `get_weather_warning_detail` | Full warning text and affected areas |
| `get_heavy_rain_warning` | Heavy rain / extremely heavy rain advisories |
| `get_cold_warning` | Low temperature advisories and affected areas |
| `get_heat_warning` | High temperature alerts and affected areas |
| `get_typhoon_warning` | Typhoon warnings (content, forecast track, affected areas) |
| `get_tropical_cyclone_track` | Active tropical cyclone track forecasts |

### Numerical (數值預報) (1)

| Tool | Description |
|------|-------------|
| `get_heat_injury_index` | Heat injury index forecast |

### Astronomy (天文) (2)

| Tool | Description |
|------|-------------|
| `get_sunrise_sunset` | Sunrise, sunset and twilight times by county |
| `get_moonrise_moonset` | Moonrise, moonset times and moon phase by county |

## Quick Start

### Install

```bash
pip install mcp-cwa
```

Or clone and install locally:

```bash
git clone https://github.com/asgard-ai-platform/mcp-cwa.git
cd mcp-cwa
uv venv && source .venv/bin/activate
uv pip install -e .
```

### Use with Claude Code

```bash
claude mcp add --transport stdio cwa -e CWA_API_KEY=your-api-key -- mcp-cwa
```

### Use with Claude Desktop

Add to your `claude_desktop_config.json`:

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

When running from a local clone instead, use `"command": "python3"`, `"args": ["mcp_server.py"]` and `"cwd": "/path/to/mcp-cwa"`.

### Get API Key

1. Register at [CWA Open Data Platform](https://opendata.cwa.gov.tw/)
2. After registration, obtain your authorization code from the member page

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `CWA_API_KEY` | Yes | CWA Open Data API authorization code |

## Example Usage

```
User: 臺北市現在天氣如何？
Agent: [calls get_weather_observation(county_name="臺北市")]

User: 最近有地震嗎？
Agent: [calls get_significant_earthquake(limit=3)]

User: 明天高雄日出時間？
Agent: [calls get_sunrise_sunset(county_name="高雄市", date="2025-04-16")]
```

## Development

```bash
# Install dependencies
uv venv && source .venv/bin/activate
uv pip install -e .

# Run E2E tests (requires real API key)
CWA_API_KEY=CWA-xxx python3 tests/test_all_tools.py
```

## API Reference

All tools query the CWA Open Data API at `https://opendata.cwa.gov.tw/api/v1/rest/datastore/{dataset_id}`.

See [_spec/api-tools-list.md](_spec/api-tools-list.md) for the complete endpoint inventory.

## License

MIT — see [LICENSE](LICENSE)
