"""
地震類 Tools — 地震報告、海嘯資訊

涵蓋: 海嘯資訊、顯著有感地震報告（中/英）、小區域有感地震報告（中/英）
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
# Tool 17: get_tsunami_info — 海嘯資訊
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tsunami_info(
    limit: Optional[int] = Field(default=None, description="回傳筆數上限"),
) -> dict:
    """查詢海嘯資訊（E-A0014-001）。提供海嘯警報及相關資訊。"""
    params = {}
    if _is_set(limit):
        params["limit"] = str(limit)
    return api_get("E-A0014-001", params)


# ============================================================
# Tool 18: get_significant_earthquake — 顯著有感地震報告
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_significant_earthquake(
    limit: Optional[int] = Field(default=None, description="回傳筆數上限"),
) -> dict:
    """查詢顯著有感地震報告（E-A0015-001）。提供規模較大的有感地震詳細資訊，含震央位置、深度、規模、各地震度。"""
    params = {}
    if _is_set(limit):
        params["limit"] = str(limit)
    return api_get("E-A0015-001", params)


# ============================================================
# Tool 19: get_significant_earthquake_en — 顯著有感地震報告（英文）
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_significant_earthquake_en(
    limit: Optional[int] = Field(default=None, description="Number of records to return"),
) -> dict:
    """Query significant earthquake reports in English (E-A0015-002). Includes epicenter, depth, magnitude, and seismic intensity by area."""
    params = {}
    if _is_set(limit):
        params["limit"] = str(limit)
    return api_get("E-A0015-002", params)


# ============================================================
# Tool 20: get_local_earthquake — 小區域有感地震報告
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_local_earthquake(
    limit: Optional[int] = Field(default=None, description="回傳筆數上限"),
) -> dict:
    """查詢小區域有感地震報告（E-A0016-001）。提供規模較小但局部有感的地震資訊。"""
    params = {}
    if _is_set(limit):
        params["limit"] = str(limit)
    return api_get("E-A0016-001", params)


# ============================================================
# Tool 21: get_local_earthquake_en — 小區域有感地震報告（英文）
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_local_earthquake_en(
    limit: Optional[int] = Field(default=None, description="Number of records to return"),
) -> dict:
    """Query local felt earthquake reports in English (E-A0016-002). Includes smaller magnitude earthquakes felt in specific areas."""
    params = {}
    if _is_set(limit):
        params["limit"] = str(limit)
    return api_get("E-A0016-002", params)
