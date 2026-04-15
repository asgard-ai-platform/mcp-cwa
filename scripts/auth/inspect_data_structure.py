"""
CWA MCP Server API 資料結構檢視工具

查詢各端點並印出回應結構，用於開發時了解資料格式。
用法: python scripts/auth/inspect_data_structure.py [dataset_id]
"""
import sys
import os
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from tools.base_tool import api_get


def inspect(dataset_id: str, params: dict | None = None):
    print(f"\n{'='*60}")
    print(f"Dataset: {dataset_id}")
    print(f"{'='*60}")

    query = {"limit": "1"}
    if params:
        query.update(params)

    result = api_get(dataset_id, query)

    if "error" in result:
        print(f"Error: {result['error']}")
        return

    print(json.dumps(result, ensure_ascii=False, indent=2)[:3000])
    print("...")


def main():
    if len(sys.argv) > 1:
        dataset_id = sys.argv[1]
        inspect(dataset_id)
    else:
        # 每個分類各抽一個端點檢視
        samples = [
            ("F-C0032-001", {"locationName": "臺北市"}),
            ("O-A0001-001", {"StationName": "臺北"}),
            ("E-A0015-001", None),
            ("C-B0024-001", None),
            ("W-C0033-001", None),
            ("M-A0085-001", None),
            ("A-B0062-001", {"CountyName": "臺北市"}),
        ]
        for ds_id, params in samples:
            inspect(ds_id, params)


if __name__ == "__main__":
    main()
