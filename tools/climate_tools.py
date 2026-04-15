"""
氣候類 Tools — 氣候觀測、雨量、月平均、測站資訊

涵蓋: 氣候觀測 30 天、日雨量、月平均、有人站/無人站測站資訊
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
# Tool 22: get_climate_observation_30day — 氣候觀測（30天）
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_climate_observation_30day(
    station_name: Optional[str] = Field(default=None, description="測站名稱，如「臺北」「高雄」"),
) -> dict:
    """查詢氣候觀測資料最近 30 天（C-B0024-001）。包含每日溫度、雨量、日照等氣候統計。"""
    params = {}
    if _is_set(station_name):
        params["StationName"] = station_name
    return api_get("C-B0024-001", params)


# ============================================================
# Tool 23: get_daily_rainfall — 日雨量資料
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_daily_rainfall(
    station_name: Optional[str] = Field(default=None, description="測站名稱"),
) -> dict:
    """查詢日雨量資料（C-B0025-001）。提供各測站每日累積雨量。"""
    params = {}
    if _is_set(station_name):
        params["StationName"] = station_name
    return api_get("C-B0025-001", params)


# ============================================================
# Tool 24: get_monthly_average — 月平均資料
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_monthly_average(
    station_name: Optional[str] = Field(default=None, description="測站名稱"),
) -> dict:
    """查詢月平均資料（C-B0027-001）。提供各測站月平均溫度、雨量等統計資料。"""
    params = {}
    if _is_set(station_name):
        params["StationName"] = station_name
    return api_get("C-B0027-001", params)


# ============================================================
# Tool 25: get_station_info_manned — 有人測站資訊
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_station_info_manned(
    station_name: Optional[str] = Field(default=None, description="測站名稱"),
) -> dict:
    """查詢有人氣象測站基本資訊（C-B0074-001）。包含站號、站名、經緯度、海拔高度等。"""
    params = {}
    if _is_set(station_name):
        params["StationName"] = station_name
    return api_get("C-B0074-001", params)


# ============================================================
# Tool 26: get_station_info_unmanned — 無人測站資訊
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_station_info_unmanned(
    station_name: Optional[str] = Field(default=None, description="測站名稱"),
) -> dict:
    """查詢無人自動氣象測站基本資訊（C-B0074-002）。包含站號、站名、經緯度、海拔高度等。"""
    params = {}
    if _is_set(station_name):
        params["StationName"] = station_name
    return api_get("C-B0074-002", params)
