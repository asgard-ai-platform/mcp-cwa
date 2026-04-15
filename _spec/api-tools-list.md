# CWA Open Data API 端點清單

> 來源：https://opendata.cwa.gov.tw/dist/opendata-swagger.html
> 所有端點均為 GET，路徑格式：`/v1/rest/datastore/{dataset_id}`

## 1. 預報 Forecast（51 endpoints）

| Dataset ID | 說明 | 工具 |
|-----------|------|------|
| F-C0032-001 | 一般天氣預報-今明36小時天氣預報 | `get_weather_forecast_36h` |
| F-D0047-001 | 宜蘭縣鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-003 | 宜蘭縣鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-005 | 桃園市鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-007 | 桃園市鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-009 | 新竹縣鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-011 | 新竹縣鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-013 | 苗栗縣鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-015 | 苗栗縣鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-017 | 彰化縣鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-019 | 彰化縣鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-021 | 南投縣鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-023 | 南投縣鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-025 | 雲林縣鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-027 | 雲林縣鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-029 | 嘉義縣鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-031 | 嘉義縣鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-033 | 屏東縣鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-035 | 屏東縣鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-037 | 臺東縣鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-039 | 臺東縣鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-041 | 花蓮縣鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-043 | 花蓮縣鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-045 | 澎湖縣鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-047 | 澎湖縣鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-049 | 基隆市鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-051 | 基隆市鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-053 | 新竹市鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-055 | 新竹市鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-057 | 嘉義市鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-059 | 嘉義市鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-061 | 臺北市鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-063 | 臺北市鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-065 | 高雄市鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-067 | 高雄市鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-069 | 新北市鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-071 | 新北市鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-073 | 臺中市鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-075 | 臺中市鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-077 | 臺南市鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-079 | 臺南市鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-081 | 連江縣鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-083 | 連江縣鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-085 | 金門縣鄉鎮天氣預報-3天 | `get_township_forecast_3day` |
| F-D0047-087 | 金門縣鄉鎮天氣預報-1週 | `get_township_forecast_1week` |
| F-D0047-093 | 全臺鄉鎮天氣預報 | `get_all_township_forecast` |
| F-A0021-001 | 潮汐預報 | `get_tidal_forecast` |
| F-A0085-002 | 低溫傷害預報-5天 | `get_cold_injury_forecast_5day` |
| F-A0085-003 | 低溫傷害預報-72小時 | `get_cold_injury_forecast_72h` |
| F-A0085-004 | 溫差預報-5天 | `get_temp_diff_forecast_5day` |
| F-A0085-005 | 溫差預報-72小時 | `get_temp_diff_forecast_72h` |

## 2. 觀測 Observation（7 endpoints）

| Dataset ID | 說明 | 工具 |
|-----------|------|------|
| O-A0001-001 | 現在天氣觀測報告 | `get_weather_observation` |
| O-A0002-001 | 自動雨量站觀測資料 | `get_rainfall_observation` |
| O-A0003-001 | 現在天氣觀測報告-10分鐘 | `get_weather_observation_10min` |
| O-A0005-001 | 紫外線指數 | `get_uv_index` |
| O-A0006-002 | 臭氧觀測資料 | `get_ozone_observation` |
| O-B0075-001 | 海象觀測資料-48小時 | `get_marine_observation_48h` |
| O-B0075-002 | 海象觀測資料-30天 | `get_marine_observation_30day` |

## 3. 地震 Earthquake（5 endpoints）

| Dataset ID | 說明 | 工具 |
|-----------|------|------|
| E-A0014-001 | 海嘯資訊 | `get_tsunami_info` |
| E-A0015-001 | 顯著有感地震報告 | `get_significant_earthquake` |
| E-A0015-002 | 顯著有感地震報告（英文） | `get_significant_earthquake_en` |
| E-A0016-001 | 小區域有感地震報告 | `get_local_earthquake` |
| E-A0016-002 | 小區域有感地震報告（英文） | `get_local_earthquake_en` |

## 4. 氣候 Climate（5 endpoints）

| Dataset ID | 說明 | 工具 |
|-----------|------|------|
| C-B0024-001 | 氣候觀測資料-30天 | `get_climate_observation_30day` |
| C-B0025-001 | 日雨量資料 | `get_daily_rainfall` |
| C-B0027-001 | 月平均資料 | `get_monthly_average` |
| C-B0074-001 | 測站資訊-有人站 | `get_station_info_manned` |
| C-B0074-002 | 測站資訊-無人站 | `get_station_info_unmanned` |

## 5. 警特報 Warning（7 endpoints）

| Dataset ID | 說明 | 工具 |
|-----------|------|------|
| W-C0033-001 | 天氣警特報-依縣市 | `get_weather_warning_by_county` |
| W-C0033-002 | 天氣警特報-詳細 | `get_weather_warning_detail` |
| W-C0033-003 | 豪（大）雨特報 | `get_heavy_rain_warning` |
| W-C0033-004 | 低溫特報 | `get_cold_warning` |
| W-C0033-005 | 高溫資訊 | `get_heat_warning` |
| W-C0034-001 | 颱風警報 | `get_typhoon_warning` |
| W-C0034-005 | 熱帶氣旋路徑 | `get_tropical_cyclone_track` |

## 6. 數值預報 Numerical（1 endpoint）

| Dataset ID | 說明 | 工具 |
|-----------|------|------|
| M-A0085-001 | 熱傷害指數 | `get_heat_injury_index` |

## 7. 天文 Astronomy（2 endpoints）

| Dataset ID | 說明 | 工具 |
|-----------|------|------|
| A-B0062-001 | 日出日沒 | `get_sunrise_sunset` |
| A-B0063-001 | 月出月沒 | `get_moonrise_moonset` |

---

**總計：80 dataset IDs → 36 tools**（44 個鄉鎮預報 dataset 由 2 個 tool 透過 county 參數動態路由）
