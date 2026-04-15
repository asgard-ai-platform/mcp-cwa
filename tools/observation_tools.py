"""
觀測類 Tools — 即時氣象觀測、雨量、紫外線、臭氧、海象

涵蓋: 即時天氣觀測、雨量觀測、10分鐘觀測、紫外線指數、臭氧、海象（48h/30d）
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get, _is_set


# ============================================================
# Tool 10: get_weather_observation — 現在天氣觀測
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_weather_observation(
    station_name: Optional[str] = Field(default=None, description="測站名稱，如「臺北」「高雄」「花蓮」"),
    county_name: Optional[str] = Field(default=None, description="縣市名稱，如「臺北市」，用於篩選該縣市的測站"),
) -> dict:
    """查詢現在天氣觀測報告（O-A0001-001）。包含溫度、濕度、風速、氣壓等即時觀測資料。"""
    params = {}
    if _is_set(station_name):
        params["StationName"] = station_name
    if _is_set(county_name):
        params["locationName"] = county_name
    return api_get("O-A0001-001", params)


# ============================================================
# Tool 11: get_rainfall_observation — 自動雨量站觀測
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_rainfall_observation(
    station_name: Optional[str] = Field(default=None, description="測站名稱"),
    county_name: Optional[str] = Field(default=None, description="縣市名稱，用於篩選該縣市的測站"),
) -> dict:
    """查詢自動雨量站觀測資料（O-A0002-001）。包含各雨量站的即時累積雨量。"""
    params = {}
    if _is_set(station_name):
        params["StationName"] = station_name
    if _is_set(county_name):
        params["locationName"] = county_name
    return api_get("O-A0002-001", params)


# ============================================================
# Tool 12: get_weather_observation_10min — 10分鐘天氣觀測
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_weather_observation_10min(
    station_name: Optional[str] = Field(default=None, description="測站名稱"),
    county_name: Optional[str] = Field(default=None, description="縣市名稱"),
) -> dict:
    """查詢現在天氣觀測報告-每 10 分鐘（O-A0003-001）。提供更即時的觀測資料。"""
    params = {}
    if _is_set(station_name):
        params["StationName"] = station_name
    if _is_set(county_name):
        params["locationName"] = county_name
    return api_get("O-A0003-001", params)


# ============================================================
# Tool 13: get_uv_index — 紫外線指數
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_uv_index(
    station_name: Optional[str] = Field(default=None, description="測站名稱"),
    county_name: Optional[str] = Field(default=None, description="縣市名稱"),
) -> dict:
    """查詢紫外線指數觀測資料（O-A0005-001）。包含各地紫外線指數及曝曬等級。"""
    params = {}
    if _is_set(station_name):
        params["StationName"] = station_name
    if _is_set(county_name):
        params["locationName"] = county_name
    return api_get("O-A0005-001", params)


# ============================================================
# Tool 14: get_ozone_observation — 臭氧觀測
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_ozone_observation(
    station_name: Optional[str] = Field(default=None, description="測站名稱"),
    county_name: Optional[str] = Field(default=None, description="縣市名稱"),
) -> dict:
    """查詢臭氧觀測資料（O-A0006-002）。包含各地臭氧濃度觀測數據。"""
    params = {}
    if _is_set(station_name):
        params["StationName"] = station_name
    if _is_set(county_name):
        params["locationName"] = county_name
    return api_get("O-A0006-002", params)


# ============================================================
# Tool 15: get_marine_observation_48h — 海象觀測（48小時）
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_marine_observation_48h(
    station_name: Optional[str] = Field(default=None, description="海象觀測站名稱"),
) -> dict:
    """查詢海象觀測資料最近 48 小時（O-B0075-001）。包含波高、風速、海溫等。"""
    params = {}
    if _is_set(station_name):
        params["StationName"] = station_name
    return api_get("O-B0075-001", params)


# ============================================================
# Tool 16: get_marine_observation_30day — 海象觀測（30天）
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_marine_observation_30day(
    station_name: Optional[str] = Field(default=None, description="海象觀測站名稱"),
) -> dict:
    """查詢海象觀測資料最近 30 天（O-B0075-002）。包含波高、風速、海溫等歷史資料。"""
    params = {}
    if _is_set(station_name):
        params["StationName"] = station_name
    return api_get("O-B0075-002", params)
