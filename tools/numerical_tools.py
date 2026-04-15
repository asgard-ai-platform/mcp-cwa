"""
數值預報類 Tools — 熱傷害指數

涵蓋: 熱傷害指數預報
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
# Tool 34: get_heat_injury_index — 熱傷害指數
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_heat_injury_index(
    location_name: Optional[str] = Field(default=None, description="地區名稱"),
) -> dict:
    """查詢熱傷害指數預報（M-A0085-001）。提供各地熱傷害風險等級預報資訊。"""
    params = {}
    if _is_set(location_name):
        params["locationName"] = location_name
    return api_get("M-A0085-001", params)
