"""
CWA Open Data API 基底工具 — HTTP GET 請求、重試、錯誤處理共用邏輯

所有端點均為 GET /v1/rest/datastore/{dataset_id}，認證透過 query param Authorization。
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import ssl
import time

import requests
import urllib3
from requests.adapters import HTTPAdapter

from config.settings import get_url, get_auth_params

# CWA 伺服器憑證缺少 Subject Key Identifier，Python 3.13+ 的 ssl 模組
# 即使 verify=False 也會在 handshake 階段拒絕。透過自訂 SSL context 繞過。
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class _CWAAdapter(HTTPAdapter):
    """Skip SSL certificate verification for CWA endpoints.

    CWA server cert is missing Subject Key Identifier — Python 3.13's
    ssl module rejects it even with verify=False.  We build the context
    from scratch so the stricter create_urllib3_context() is never called.
    """

    def init_poolmanager(self, *args, **kwargs):
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        kwargs["ssl_context"] = ctx
        return super().init_poolmanager(*args, **kwargs)


_session = requests.Session()
_session.mount("https://", _CWAAdapter())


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
    return _retry_request(lambda: _session.get(url, params=query, timeout=60))
