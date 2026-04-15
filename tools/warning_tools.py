"""
警特報類 Tools — 天氣警特報、豪大雨、低溫、高溫、颱風

涵蓋: 天氣警特報（依縣市/詳細）、豪大雨特報、低溫特報、高溫資訊、颱風警報、熱帶氣旋路徑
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
# Tool 27: get_weather_warning_by_county — 天氣警特報（依縣市）
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_weather_warning_by_county(
    location_name: Optional[str] = Field(default=None, description="縣市名稱，如「臺北市」「高雄市」，不填則回傳全部"),
) -> dict:
    """查詢天氣警特報-依縣市分類（W-C0033-001）。查看指定縣市目前生效的警特報。"""
    params = {}
    if _is_set(location_name):
        params["locationName"] = location_name
    return api_get("W-C0033-001", params)


# ============================================================
# Tool 28: get_weather_warning_detail — 天氣警特報（詳細）
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_weather_warning_detail() -> dict:
    """查詢天氣警特報詳細內容（W-C0033-002）。包含完整的警特報文字敘述及影響區域。"""
    return api_get("W-C0033-002")


# ============================================================
# Tool 29: get_heavy_rain_warning — 豪（大）雨特報
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_heavy_rain_warning() -> dict:
    """查詢豪（大）雨特報（W-C0033-003）。提供目前生效的大雨或豪雨特報資訊。"""
    return api_get("W-C0033-003")


# ============================================================
# Tool 30: get_cold_warning — 低溫特報
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_cold_warning() -> dict:
    """查詢低溫特報（W-C0033-004）。提供目前生效的低溫特報資訊及影響區域。"""
    return api_get("W-C0033-004")


# ============================================================
# Tool 31: get_heat_warning — 高溫資訊
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_heat_warning() -> dict:
    """查詢高溫資訊（W-C0033-005）。提供目前生效的高溫警示資訊及影響區域。"""
    return api_get("W-C0033-005")


# ============================================================
# Tool 32: get_typhoon_warning — 颱風警報
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_typhoon_warning() -> dict:
    """查詢颱風警報（W-C0034-001）。提供目前生效的颱風警報內容、預測路徑及影響區域。"""
    return api_get("W-C0034-001")


# ============================================================
# Tool 33: get_tropical_cyclone_track — 熱帶氣旋路徑
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tropical_cyclone_track() -> dict:
    """查詢熱帶氣旋路徑資訊（W-C0034-005）。提供目前活動中的熱帶氣旋路徑預測。"""
    return api_get("W-C0034-005")
