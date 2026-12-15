# Changelog

## [0.1.1] - 2026-12-15

### Fixed
- Cap the `mcp` dependency below 2.0. mcp 2.x removed `mcp.server.fastmcp`, so fresh installs that resolved mcp 2.x failed at startup.

## [0.1.0] - 2026-04-15

### Added
- Initial release with 36 read-only tools across 7 weather data categories
- **Forecast tools (9)**: `get_weather_forecast_36h`, `get_township_forecast_3day`, `get_township_forecast_1week`, `get_all_township_forecast`, `get_tidal_forecast`, `get_cold_injury_forecast_5day`, `get_cold_injury_forecast_72h`, `get_temp_diff_forecast_5day`, `get_temp_diff_forecast_72h`
- **Observation tools (7)**: `get_weather_observation`, `get_rainfall_observation`, `get_weather_observation_10min`, `get_uv_index`, `get_ozone_observation`, `get_marine_observation_48h`, `get_marine_observation_30day`
- **Earthquake tools (5)**: `get_tsunami_info`, `get_significant_earthquake`, `get_significant_earthquake_en`, `get_local_earthquake`, `get_local_earthquake_en`
- **Climate tools (5)**: `get_climate_observation_30day`, `get_daily_rainfall`, `get_monthly_average`, `get_station_info_manned`, `get_station_info_unmanned`
- **Warning tools (7)**: `get_weather_warning_by_county`, `get_weather_warning_detail`, `get_heavy_rain_warning`, `get_cold_warning`, `get_heat_warning`, `get_typhoon_warning`, `get_tropical_cyclone_track`
- **Numerical tools (1)**: `get_heat_injury_index`
- **Astronomy tools (2)**: `get_sunrise_sunset`, `get_moonrise_moonset`
- 22 county-to-dataset mapping for township forecasts (3-day and 1-week)
- 80 API endpoints registered in config/settings.py
- `_spec/api-tools-list.md` — full API endpoint inventory
- `_spec/tool-manifest.json` — structured tool manifest
- E2E tests (36/36 pass) with real CWA API key
