#!/usr/bin/env python3
"""
CWA (中央氣象署) Open Data MCP Server — 供 Claude Code / Claude Cowork 調用

透過 MCP Python SDK stdio 傳輸，暴露 CWA Open Data API 查詢工具。
涵蓋 7 個資料分類、36 個查詢工具。

使用方式:
  1. 在 .mcp.json 中設定（見專案根目錄範例）
  2. 或手動啟動: python mcp_server.py
"""
import sys
import os

# 確保能 import tools 模組與 app
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 匯入工具模組以觸發 @mcp.tool() 裝飾器的副作用（工具註冊）
import tools.forecast_tools      # noqa: F401 — 9 tools
import tools.observation_tools   # noqa: F401 — 7 tools
import tools.earthquake_tools    # noqa: F401 — 5 tools
import tools.climate_tools       # noqa: F401 — 5 tools
import tools.warning_tools       # noqa: F401 — 7 tools
import tools.numerical_tools     # noqa: F401 — 1 tool
import tools.astronomy_tools     # noqa: F401 — 2 tools

from app import mcp


def main():
    mcp.run()  # 預設 stdio transport


if __name__ == "__main__":
    main()
