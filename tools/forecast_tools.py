"""
預報類 Tools — 天氣預報、鄉鎮預報、潮汐、低溫傷害、溫差預報

涵蓋: 36 小時天氣預報、鄉鎮 3 天 / 1 週預報、全臺鄉鎮預報、潮汐、低溫傷害、溫差
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get, _is_set
from config.settings import TOWNSHIP_3DAY, TOWNSHIP_1WEEK


# ============================================================
# Tool 1: get_weather_forecast_36h — 今明 36 小時天氣預報
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_weather_forecast_36h(
    location_name: Optional[str] = Field(default=None, description="縣市名稱，如「臺北市」「高雄市」，不填則回傳全部縣市"),
    element_name: Optional[str] = Field(default=None, description="氣象要素名稱，如 Wx（天氣現象）、PoP（降雨機率）、MinT/MaxT（溫度）、CI（舒適度）"),
) -> dict:
    """查詢今明 36 小時天氣預報（F-C0032-001）。可依縣市、氣象要素篩選。"""
    params = {}
    if _is_set(location_name):
        params["locationName"] = location_name
    if _is_set(element_name):
        params["elementName"] = element_name
    return api_get("F-C0032-001", params)


# ============================================================
# Tool 2: get_township_forecast_3day — 鄉鎮天氣預報（3天）
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_township_forecast_3day(
    county: str = Field(..., description="縣市名稱（22 縣市之一），如「臺北市」「新北市」「高雄市」"),
    location_name: Optional[str] = Field(default=None, description="鄉鎮區名稱，如「中正區」「板橋區」，不填則回傳該縣市全部鄉鎮"),
    element_name: Optional[str] = Field(default=None, description="氣象要素名稱，如 Wx、PoP12h、T、MinT、MaxT、RH"),
) -> dict:
    """查詢指定縣市的鄉鎮天氣預報（3 天）。需指定縣市名稱，可選擇鄉鎮和氣象要素。"""
    dataset_id = TOWNSHIP_3DAY.get(county)
    if not dataset_id:
        return {"error": f"不支援的縣市名稱: {county}。支援的縣市: {', '.join(TOWNSHIP_3DAY.keys())}", "code": 400}
    params = {}
    if _is_set(location_name):
        params["LocationName"] = location_name
    if _is_set(element_name):
        params["ElementName"] = element_name
    return api_get(dataset_id, params)


# ============================================================
# Tool 3: get_township_forecast_1week — 鄉鎮天氣預報（1週）
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_township_forecast_1week(
    county: str = Field(..., description="縣市名稱（22 縣市之一），如「臺北市」「新北市」「高雄市」"),
    location_name: Optional[str] = Field(default=None, description="鄉鎮區名稱，如「中正區」「板橋區」，不填則回傳該縣市全部鄉鎮"),
    element_name: Optional[str] = Field(default=None, description="氣象要素名稱，如 Wx、PoP12h、T、MinT、MaxT、RH"),
) -> dict:
    """查詢指定縣市的鄉鎮天氣預報（1 週）。需指定縣市名稱，可選擇鄉鎮和氣象要素。"""
    dataset_id = TOWNSHIP_1WEEK.get(county)
    if not dataset_id:
        return {"error": f"不支援的縣市名稱: {county}。支援的縣市: {', '.join(TOWNSHIP_1WEEK.keys())}", "code": 400}
    params = {}
    if _is_set(location_name):
        params["LocationName"] = location_name
    if _is_set(element_name):
        params["ElementName"] = element_name
    return api_get(dataset_id, params)


# ============================================================
# Tool 4: get_all_township_forecast — 全臺鄉鎮天氣預報
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_all_township_forecast(
    location_name: Optional[str] = Field(default=None, description="鄉鎮區名稱，如「中正區」「板橋區」"),
    element_name: Optional[str] = Field(default=None, description="氣象要素名稱，如 Wx、PoP12h、T"),
) -> dict:
    """查詢全臺灣鄉鎮天氣預報（F-D0047-089）。資料量較大，建議搭配 location_name 篩選。"""
    params = {}
    if _is_set(location_name):
        params["LocationName"] = location_name
    if _is_set(element_name):
        params["ElementName"] = element_name
    return api_get("F-D0047-089", params)


# ============================================================
# Tool 5: get_tidal_forecast — 潮汐預報
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tidal_forecast(
    location_name: Optional[str] = Field(default=None, description="潮汐觀測站名稱"),
    time_from: Optional[str] = Field(default=None, description="查詢起始時間，格式 yyyy-MM-ddTHH:mm:ss"),
    time_to: Optional[str] = Field(default=None, description="查詢結束時間，格式 yyyy-MM-ddTHH:mm:ss"),
) -> dict:
    """查詢潮汐預報（F-A0021-001）。可依觀測站名稱及時間範圍篩選。"""
    params = {}
    if _is_set(location_name):
        params["locationName"] = location_name
    if _is_set(time_from):
        params["timeFrom"] = time_from
    if _is_set(time_to):
        params["timeTo"] = time_to
    return api_get("F-A0021-001", params)


# ============================================================
# Tool 6: get_cold_injury_forecast_5day — 低溫傷害預報（5天）
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_cold_injury_forecast_5day(
    location_name: Optional[str] = Field(default=None, description="地區名稱"),
) -> dict:
    """查詢低溫傷害預報 5 天（F-A0085-002）。提供各地低溫傷害風險等級預報。"""
    params = {}
    if _is_set(location_name):
        params["locationName"] = location_name
    return api_get("F-A0085-002", params)


# ============================================================
# Tool 7: get_cold_injury_forecast_72h — 低溫傷害預報（72小時）
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_cold_injury_forecast_72h(
    location_name: Optional[str] = Field(default=None, description="地區名稱"),
) -> dict:
    """查詢低溫傷害預報 72 小時（F-A0085-003）。提供各地低溫傷害風險等級預報。"""
    params = {}
    if _is_set(location_name):
        params["locationName"] = location_name
    return api_get("F-A0085-003", params)


# ============================================================
# Tool 8: get_temp_diff_forecast_5day — 溫差預報（5天）
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_temp_diff_forecast_5day(
    location_name: Optional[str] = Field(default=None, description="地區名稱"),
) -> dict:
    """查詢溫差預報 5 天（F-A0085-004）。提供各地日夜溫差預報資訊。"""
    params = {}
    if _is_set(location_name):
        params["locationName"] = location_name
    return api_get("F-A0085-004", params)


# ============================================================
# Tool 9: get_temp_diff_forecast_72h — 溫差預報（72小時）
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_temp_diff_forecast_72h(
    location_name: Optional[str] = Field(default=None, description="地區名稱"),
) -> dict:
    """查詢溫差預報 72 小時（F-A0085-005）。提供各地日夜溫差預報資訊。"""
    params = {}
    if _is_set(location_name):
        params["locationName"] = location_name
    return api_get("F-A0085-005", params)
