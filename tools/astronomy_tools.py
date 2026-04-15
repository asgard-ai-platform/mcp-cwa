"""
天文類 Tools — 日出日沒、月出月沒

涵蓋: 日出日沒時刻、月出月沒時刻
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
# Tool 35: get_sunrise_sunset — 日出日沒
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_sunrise_sunset(
    county_name: Optional[str] = Field(default=None, description="縣市名稱，如「臺北市」「高雄市」"),
    date: Optional[str] = Field(default=None, description="查詢日期，格式 yyyy-MM-dd"),
) -> dict:
    """查詢日出日沒時刻（A-B0062-001）。提供各縣市日出、日沒、曙光、暮光時刻。"""
    params = {}
    if _is_set(county_name):
        params["CountyName"] = county_name
    if _is_set(date):
        params["Date"] = date
    return api_get("A-B0062-001", params)


# ============================================================
# Tool 36: get_moonrise_moonset — 月出月沒
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_moonrise_moonset(
    county_name: Optional[str] = Field(default=None, description="縣市名稱，如「臺北市」「高雄市」"),
    date: Optional[str] = Field(default=None, description="查詢日期，格式 yyyy-MM-dd"),
) -> dict:
    """查詢月出月沒時刻（A-B0063-001）。提供各縣市月出、月沒時刻及月相資訊。"""
    params = {}
    if _is_set(county_name):
        params["CountyName"] = county_name
    if _is_set(date):
        params["Date"] = date
    return api_get("A-B0063-001", params)
