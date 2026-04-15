"""
CWA Open Data API 基底工具 — HTTP GET 請求、重試、錯誤處理共用邏輯

所有端點均為 GET /v1/rest/datastore/{dataset_id}，認證透過 query param Authorization。
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import time

import requests

from config.settings import get_url, get_auth_params


def _is_set(value):
    """判斷 tool 參數是否有實際值（排除 pydantic FieldInfo 預設物件）。

    FastMCP 透過 MCP 協議呼叫時會正確解析 Field()，但 Python 直接呼叫時
    未提供的 Optional 參數預設值為 FieldInfo 物件（truthy），需額外檢查。
    """
    return isinstance(value, (str, int, float, bool))


def _retry_request(request_fn, retries=3):
    """帶重試的 HTTP 請求執行器"""
    for attempt in range(retries):
        try:
            response = request_fn()
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as exc:
            status = exc.response.status_code if exc.response else 0
            if status < 500 or attempt == retries - 1:
                return {"error": str(exc), "code": status}
            time.sleep(2 ** attempt)
        except requests.exceptions.RequestException as exc:
            if attempt == retries - 1:
                return {"error": str(exc), "code": 0}
            time.sleep(2 ** attempt)
    return {"error": "Max retries exceeded", "code": 0}


def api_get(dataset_id, params=None):
    """GET /v1/rest/datastore/{dataset_id} with auth"""
    try:
        url = get_url(dataset_id)
        query = get_auth_params()
    except (ValueError, RuntimeError) as exc:
        return {"error": str(exc), "code": 400}
    query["format"] = "JSON"
    if params:
        query.update(params)
    return _retry_request(lambda: requests.get(url, params=query, timeout=60))
