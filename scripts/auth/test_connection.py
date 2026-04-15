"""
CWA MCP Server 連線測試

驗證 CWA_API_KEY 是否有效，並查詢一筆測試資料。
用法: python scripts/auth/test_connection.py
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from tools.base_tool import api_get


def main():
    print("Testing CWA API connection...")
    print(f"CWA_API_KEY set: {'Yes' if os.environ.get('CWA_API_KEY') else 'No'}")
    print()

    # 使用現在天氣觀測（資料量小）測試連線
    result = api_get("O-A0001-001", {"StationName": "臺北", "limit": "1"})

    if "error" in result:
        print(f"❌ Connection failed: {result['error']}")
        sys.exit(1)

    success = result.get("success")
    print(f"✅ Connection successful! (success={success})")

    records = result.get("records", {})
    locations = records.get("Station", records.get("location", []))
    if locations:
        print(f"   Sample station: {locations[0] if isinstance(locations, list) else locations}")


if __name__ == "__main__":
    main()
