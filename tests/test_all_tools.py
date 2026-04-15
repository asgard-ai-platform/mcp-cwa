#!/usr/bin/env python3
"""
端對端測試 — 驗證所有 36 個 Tools 可正常呼叫 CWA Open Data API 並回傳結果

需要設定環境變數 CWA_API_KEY。
Usage:
  CWA_API_KEY=CWA-xxx python3 tests/test_all_tools.py
"""
import sys
import os
import json
import traceback

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 匯入工具模組
import tools.forecast_tools
import tools.observation_tools
import tools.earthquake_tools
import tools.climate_tools
import tools.warning_tools
import tools.numerical_tools
import tools.astronomy_tools

from tools.forecast_tools import (
    get_weather_forecast_36h,
    get_township_forecast_3day,
    get_township_forecast_1week,
    get_all_township_forecast,
    get_tidal_forecast,
    get_cold_injury_forecast_5day,
    get_cold_injury_forecast_72h,
    get_temp_diff_forecast_5day,
    get_temp_diff_forecast_72h,
)
from tools.observation_tools import (
    get_weather_observation,
    get_rainfall_observation,
    get_weather_observation_10min,
    get_uv_index,
    get_ozone_observation,
    get_marine_observation_48h,
    get_marine_observation_30day,
)
from tools.earthquake_tools import (
    get_tsunami_info,
    get_significant_earthquake,
    get_significant_earthquake_en,
    get_local_earthquake,
    get_local_earthquake_en,
)
from tools.climate_tools import (
    get_climate_observation_30day,
    get_daily_rainfall,
    get_monthly_average,
    get_station_info_manned,
    get_station_info_unmanned,
)
from tools.warning_tools import (
    get_weather_warning_by_county,
    get_weather_warning_detail,
    get_heavy_rain_warning,
    get_cold_warning,
    get_heat_warning,
    get_typhoon_warning,
    get_tropical_cyclone_track,
)
from tools.numerical_tools import get_heat_injury_index
from tools.astronomy_tools import get_sunrise_sunset, get_moonrise_moonset

from app import mcp
import config.settings as settings
import asyncio


def run_test(name, fn, **kwargs):
    """執行一個 Tool 並印出結果摘要"""
    print(f"\n{'─' * 50}")
    print(f"🔧 {name}")
    print(f"   params: {kwargs}")
    try:
        result = fn(**kwargs)
        if "error" in result:
            print(f"   ❌ Error: {result['error']}")
            return False

        # 印出 key-level 摘要
        success = result.get("success", "?")
        records = result.get("records", {})
        if isinstance(records, dict):
            keys = list(records.keys())
            # 計算資料量
            for k in keys:
                v = records[k]
                if isinstance(v, list):
                    print(f"   records.{k}: [{len(v)} items]")
                    if v:
                        first = v[0]
                        if isinstance(first, dict):
                            print(f"     first keys: {list(first.keys())[:8]}")
                elif isinstance(v, str) and len(v) > 100:
                    print(f"   records.{k}: {v[:100]}...")
                else:
                    print(f"   records.{k}: {v}")
        print(f"   success: {success}")
        print(f"   ✅ OK")
        return True
    except Exception as e:
        print(f"   ❌ Exception: {e}")
        traceback.print_exc()
        return False


if __name__ == "__main__":
    api_key = settings.CWA_API_KEY
    if not api_key:
        print("❌ CWA_API_KEY 未設定，請 export CWA_API_KEY=CWA-xxxx 再執行")
        sys.exit(1)

    print("=" * 60)
    print("CWA Open Data API Tools 端對端測試")
    print("=" * 60)
    print(f"BASE_URL : {settings.BASE_URL}")
    print(f"API_KEY  : {'***' + api_key[-8:] if len(api_key) > 8 else '(too short)'}")

    tools_list = asyncio.run(mcp.list_tools())
    print(f"\n共 {len(tools_list)} 個 Tools 待測試\n")

    results = {}

    # === 預報類 (9 tools) ===
    results["get_weather_forecast_36h"] = run_test(
        "get_weather_forecast_36h", get_weather_forecast_36h,
        location_name="臺北市", element_name="Wx",
    )
    results["get_township_forecast_3day"] = run_test(
        "get_township_forecast_3day", get_township_forecast_3day,
        county="臺北市", location_name="中正區",
    )
    results["get_township_forecast_1week"] = run_test(
        "get_township_forecast_1week", get_township_forecast_1week,
        county="高雄市",
    )
    results["get_all_township_forecast"] = run_test(
        "get_all_township_forecast", get_all_township_forecast,
        location_name="板橋區",
    )
    results["get_tidal_forecast"] = run_test(
        "get_tidal_forecast", get_tidal_forecast,
    )
    results["get_cold_injury_forecast_5day"] = run_test(
        "get_cold_injury_forecast_5day", get_cold_injury_forecast_5day,
    )
    results["get_cold_injury_forecast_72h"] = run_test(
        "get_cold_injury_forecast_72h", get_cold_injury_forecast_72h,
    )
    results["get_temp_diff_forecast_5day"] = run_test(
        "get_temp_diff_forecast_5day", get_temp_diff_forecast_5day,
    )
    results["get_temp_diff_forecast_72h"] = run_test(
        "get_temp_diff_forecast_72h", get_temp_diff_forecast_72h,
    )

    # === 觀測類 (7 tools) ===
    results["get_weather_observation"] = run_test(
        "get_weather_observation", get_weather_observation,
        county_name="臺北市",
    )
    results["get_rainfall_observation"] = run_test(
        "get_rainfall_observation", get_rainfall_observation,
        county_name="臺北市",
    )
    results["get_weather_observation_10min"] = run_test(
        "get_weather_observation_10min", get_weather_observation_10min,
        county_name="臺北市",
    )
    results["get_uv_index"] = run_test(
        "get_uv_index", get_uv_index,
    )
    results["get_ozone_observation"] = run_test(
        "get_ozone_observation", get_ozone_observation,
    )
    results["get_marine_observation_48h"] = run_test(
        "get_marine_observation_48h", get_marine_observation_48h,
    )
    results["get_marine_observation_30day"] = run_test(
        "get_marine_observation_30day", get_marine_observation_30day,
    )

    # === 地震類 (5 tools) ===
    results["get_tsunami_info"] = run_test(
        "get_tsunami_info", get_tsunami_info,
        limit=1,
    )
    results["get_significant_earthquake"] = run_test(
        "get_significant_earthquake", get_significant_earthquake,
        limit=2,
    )
    results["get_significant_earthquake_en"] = run_test(
        "get_significant_earthquake_en", get_significant_earthquake_en,
        limit=1,
    )
    results["get_local_earthquake"] = run_test(
        "get_local_earthquake", get_local_earthquake,
        limit=2,
    )
    results["get_local_earthquake_en"] = run_test(
        "get_local_earthquake_en", get_local_earthquake_en,
        limit=1,
    )

    # === 氣候類 (5 tools) ===
    results["get_climate_observation_30day"] = run_test(
        "get_climate_observation_30day", get_climate_observation_30day,
        station_name="臺北",
    )
    results["get_daily_rainfall"] = run_test(
        "get_daily_rainfall", get_daily_rainfall,
        station_name="臺北",
    )
    results["get_monthly_average"] = run_test(
        "get_monthly_average", get_monthly_average,
        station_name="臺北",
    )
    results["get_station_info_manned"] = run_test(
        "get_station_info_manned", get_station_info_manned,
    )
    results["get_station_info_unmanned"] = run_test(
        "get_station_info_unmanned", get_station_info_unmanned,
    )

    # === 警特報類 (7 tools) ===
    results["get_weather_warning_by_county"] = run_test(
        "get_weather_warning_by_county", get_weather_warning_by_county,
    )
    results["get_weather_warning_detail"] = run_test(
        "get_weather_warning_detail", get_weather_warning_detail,
    )
    results["get_heavy_rain_warning"] = run_test(
        "get_heavy_rain_warning", get_heavy_rain_warning,
    )
    results["get_cold_warning"] = run_test(
        "get_cold_warning", get_cold_warning,
    )
    results["get_heat_warning"] = run_test(
        "get_heat_warning", get_heat_warning,
    )
    results["get_typhoon_warning"] = run_test(
        "get_typhoon_warning", get_typhoon_warning,
    )
    results["get_tropical_cyclone_track"] = run_test(
        "get_tropical_cyclone_track", get_tropical_cyclone_track,
    )

    # === 數值預報類 (1 tool) ===
    results["get_heat_injury_index"] = run_test(
        "get_heat_injury_index", get_heat_injury_index,
    )

    # === 天文類 (2 tools) ===
    results["get_sunrise_sunset"] = run_test(
        "get_sunrise_sunset", get_sunrise_sunset,
        county_name="臺北市", date="2025-06-21",
    )
    results["get_moonrise_moonset"] = run_test(
        "get_moonrise_moonset", get_moonrise_moonset,
        county_name="臺北市", date="2025-06-21",
    )

    # === 總結 ===
    print("\n" + "=" * 60)
    print("測試結果彙整")
    print("=" * 60)
    passed = sum(1 for v in results.values() if v)
    failed = sum(1 for v in results.values() if not v)
    for name, ok in results.items():
        status = "✅" if ok else "❌"
        print(f"  {status} {name}")
    print(f"\n{'='*60}")
    print(f"  通過: {passed}/{len(results)}   失敗: {failed}/{len(results)}")
    print(f"{'='*60}")
    sys.exit(0 if failed == 0 else 1)
