"""
CWA (中央氣象署) Open Data API 設定

認證方式：Query parameter Authorization
所有端點均為 GET /v1/rest/datastore/{dataset_id}
"""
import os

CWA_API_KEY = os.environ.get("CWA_API_KEY", "")

BASE_URL = "https://opendata.cwa.gov.tw/api"

# 所有 dataset ID → API path 的對應
ENDPOINTS = {
    # --- 預報 Forecast ---
    "F-C0032-001": "/v1/rest/datastore/F-C0032-001",  # 一般天氣預報-今明36小時天氣預報
    "F-D0047-001": "/v1/rest/datastore/F-D0047-001",  # 宜蘭縣鄉鎮天氣預報-3天
    "F-D0047-003": "/v1/rest/datastore/F-D0047-003",  # 宜蘭縣鄉鎮天氣預報-1週
    "F-D0047-005": "/v1/rest/datastore/F-D0047-005",  # 桃園市鄉鎮天氣預報-3天
    "F-D0047-007": "/v1/rest/datastore/F-D0047-007",  # 桃園市鄉鎮天氣預報-1週
    "F-D0047-009": "/v1/rest/datastore/F-D0047-009",  # 新竹縣鄉鎮天氣預報-3天
    "F-D0047-011": "/v1/rest/datastore/F-D0047-011",  # 新竹縣鄉鎮天氣預報-1週
    "F-D0047-013": "/v1/rest/datastore/F-D0047-013",  # 苗栗縣鄉鎮天氣預報-3天
    "F-D0047-015": "/v1/rest/datastore/F-D0047-015",  # 苗栗縣鄉鎮天氣預報-1週
    "F-D0047-017": "/v1/rest/datastore/F-D0047-017",  # 彰化縣鄉鎮天氣預報-3天
    "F-D0047-019": "/v1/rest/datastore/F-D0047-019",  # 彰化縣鄉鎮天氣預報-1週
    "F-D0047-021": "/v1/rest/datastore/F-D0047-021",  # 南投縣鄉鎮天氣預報-3天
    "F-D0047-023": "/v1/rest/datastore/F-D0047-023",  # 南投縣鄉鎮天氣預報-1週
    "F-D0047-025": "/v1/rest/datastore/F-D0047-025",  # 雲林縣鄉鎮天氣預報-3天
    "F-D0047-027": "/v1/rest/datastore/F-D0047-027",  # 雲林縣鄉鎮天氣預報-1週
    "F-D0047-029": "/v1/rest/datastore/F-D0047-029",  # 嘉義縣鄉鎮天氣預報-3天
    "F-D0047-031": "/v1/rest/datastore/F-D0047-031",  # 嘉義縣鄉鎮天氣預報-1週
    "F-D0047-033": "/v1/rest/datastore/F-D0047-033",  # 屏東縣鄉鎮天氣預報-3天
    "F-D0047-035": "/v1/rest/datastore/F-D0047-035",  # 屏東縣鄉鎮天氣預報-1週
    "F-D0047-037": "/v1/rest/datastore/F-D0047-037",  # 臺東縣鄉鎮天氣預報-3天
    "F-D0047-039": "/v1/rest/datastore/F-D0047-039",  # 臺東縣鄉鎮天氣預報-1週
    "F-D0047-041": "/v1/rest/datastore/F-D0047-041",  # 花蓮縣鄉鎮天氣預報-3天
    "F-D0047-043": "/v1/rest/datastore/F-D0047-043",  # 花蓮縣鄉鎮天氣預報-1週
    "F-D0047-045": "/v1/rest/datastore/F-D0047-045",  # 澎湖縣鄉鎮天氣預報-3天
    "F-D0047-047": "/v1/rest/datastore/F-D0047-047",  # 澎湖縣鄉鎮天氣預報-1週
    "F-D0047-049": "/v1/rest/datastore/F-D0047-049",  # 基隆市鄉鎮天氣預報-3天
    "F-D0047-051": "/v1/rest/datastore/F-D0047-051",  # 基隆市鄉鎮天氣預報-1週
    "F-D0047-053": "/v1/rest/datastore/F-D0047-053",  # 新竹市鄉鎮天氣預報-3天
    "F-D0047-055": "/v1/rest/datastore/F-D0047-055",  # 新竹市鄉鎮天氣預報-1週
    "F-D0047-057": "/v1/rest/datastore/F-D0047-057",  # 嘉義市鄉鎮天氣預報-3天
    "F-D0047-059": "/v1/rest/datastore/F-D0047-059",  # 嘉義市鄉鎮天氣預報-1週
    "F-D0047-061": "/v1/rest/datastore/F-D0047-061",  # 臺北市鄉鎮天氣預報-3天
    "F-D0047-063": "/v1/rest/datastore/F-D0047-063",  # 臺北市鄉鎮天氣預報-1週
    "F-D0047-065": "/v1/rest/datastore/F-D0047-065",  # 高雄市鄉鎮天氣預報-3天
    "F-D0047-067": "/v1/rest/datastore/F-D0047-067",  # 高雄市鄉鎮天氣預報-1週
    "F-D0047-069": "/v1/rest/datastore/F-D0047-069",  # 新北市鄉鎮天氣預報-3天
    "F-D0047-071": "/v1/rest/datastore/F-D0047-071",  # 新北市鄉鎮天氣預報-1週
    "F-D0047-073": "/v1/rest/datastore/F-D0047-073",  # 臺中市鄉鎮天氣預報-3天
    "F-D0047-075": "/v1/rest/datastore/F-D0047-075",  # 臺中市鄉鎮天氣預報-1週
    "F-D0047-077": "/v1/rest/datastore/F-D0047-077",  # 臺南市鄉鎮天氣預報-3天
    "F-D0047-079": "/v1/rest/datastore/F-D0047-079",  # 臺南市鄉鎮天氣預報-1週
    "F-D0047-081": "/v1/rest/datastore/F-D0047-081",  # 連江縣鄉鎮天氣預報-3天
    "F-D0047-083": "/v1/rest/datastore/F-D0047-083",  # 連江縣鄉鎮天氣預報-1週
    "F-D0047-085": "/v1/rest/datastore/F-D0047-085",  # 金門縣鄉鎮天氣預報-3天
    "F-D0047-087": "/v1/rest/datastore/F-D0047-087",  # 金門縣鄉鎮天氣預報-1週
    "F-D0047-089": "/v1/rest/datastore/F-D0047-089",  # 臺灣未來3天天氣預報
    "F-D0047-091": "/v1/rest/datastore/F-D0047-091",  # 臺灣未來1週天氣預報
    "F-D0047-093": "/v1/rest/datastore/F-D0047-093",  # 全臺鄉鎮天氣預報
    "F-A0021-001": "/v1/rest/datastore/F-A0021-001",  # 潮汐預報
    "F-A0085-002": "/v1/rest/datastore/F-A0085-002",  # 低溫傷害預報-5天
    "F-A0085-003": "/v1/rest/datastore/F-A0085-003",  # 低溫傷害預報-72小時
    "F-A0085-004": "/v1/rest/datastore/F-A0085-004",  # 溫差預報-5天
    "F-A0085-005": "/v1/rest/datastore/F-A0085-005",  # 溫差預報-72小時
    # --- 觀測 Observation ---
    "O-A0001-001": "/v1/rest/datastore/O-A0001-001",  # 現在天氣觀測報告
    "O-A0002-001": "/v1/rest/datastore/O-A0002-001",  # 自動雨量站觀測資料
    "O-A0003-001": "/v1/rest/datastore/O-A0003-001",  # 現在天氣觀測報告-10分鐘
    "O-A0005-001": "/v1/rest/datastore/O-A0005-001",  # 紫外線指數
    "O-A0006-002": "/v1/rest/datastore/O-A0006-002",  # 臭氧觀測資料
    "O-B0075-001": "/v1/rest/datastore/O-B0075-001",  # 海象觀測資料-48小時
    "O-B0075-002": "/v1/rest/datastore/O-B0075-002",  # 海象觀測資料-30天
    # --- 地震 Earthquake ---
    "E-A0014-001": "/v1/rest/datastore/E-A0014-001",  # 海嘯資訊
    "E-A0015-001": "/v1/rest/datastore/E-A0015-001",  # 顯著有感地震報告
    "E-A0015-002": "/v1/rest/datastore/E-A0015-002",  # 顯著有感地震報告（英文）
    "E-A0016-001": "/v1/rest/datastore/E-A0016-001",  # 小區域有感地震報告
    "E-A0016-002": "/v1/rest/datastore/E-A0016-002",  # 小區域有感地震報告（英文）
    # --- 氣候 Climate ---
    "C-B0024-001": "/v1/rest/datastore/C-B0024-001",  # 氣候觀測資料-30天
    "C-B0025-001": "/v1/rest/datastore/C-B0025-001",  # 日雨量資料
    "C-B0027-001": "/v1/rest/datastore/C-B0027-001",  # 月平均資料
    "C-B0074-001": "/v1/rest/datastore/C-B0074-001",  # 測站資訊-有人站
    "C-B0074-002": "/v1/rest/datastore/C-B0074-002",  # 測站資訊-無人站
    # --- 警特報 Warning ---
    "W-C0033-001": "/v1/rest/datastore/W-C0033-001",  # 天氣警特報-依縣市
    "W-C0033-002": "/v1/rest/datastore/W-C0033-002",  # 天氣警特報-詳細
    "W-C0033-003": "/v1/rest/datastore/W-C0033-003",  # 豪（大）雨特報
    "W-C0033-004": "/v1/rest/datastore/W-C0033-004",  # 低溫特報
    "W-C0033-005": "/v1/rest/datastore/W-C0033-005",  # 高溫資訊
    "W-C0034-001": "/v1/rest/datastore/W-C0034-001",  # 颱風警報
    "W-C0034-005": "/v1/rest/datastore/W-C0034-005",  # 熱帶氣旋路徑
    # --- 數值預報 Numerical ---
    "M-A0085-001": "/v1/rest/datastore/M-A0085-001",  # 熱傷害指數
    # --- 天文 Astronomy ---
    "A-B0062-001": "/v1/rest/datastore/A-B0062-001",  # 日出日沒
    "A-B0063-001": "/v1/rest/datastore/A-B0063-001",  # 月出月沒
}

# 鄉鎮預報 — 縣市 → 3 天預報 dataset ID
TOWNSHIP_3DAY = {
    "宜蘭縣": "F-D0047-001",
    "桃園市": "F-D0047-005",
    "新竹縣": "F-D0047-009",
    "苗栗縣": "F-D0047-013",
    "彰化縣": "F-D0047-017",
    "南投縣": "F-D0047-021",
    "雲林縣": "F-D0047-025",
    "嘉義縣": "F-D0047-029",
    "屏東縣": "F-D0047-033",
    "臺東縣": "F-D0047-037",
    "花蓮縣": "F-D0047-041",
    "澎湖縣": "F-D0047-045",
    "基隆市": "F-D0047-049",
    "新竹市": "F-D0047-053",
    "嘉義市": "F-D0047-057",
    "臺北市": "F-D0047-061",
    "高雄市": "F-D0047-065",
    "新北市": "F-D0047-069",
    "臺中市": "F-D0047-073",
    "臺南市": "F-D0047-077",
    "連江縣": "F-D0047-081",
    "金門縣": "F-D0047-085",
}

# 鄉鎮預報 — 縣市 → 1 週預報 dataset ID
TOWNSHIP_1WEEK = {
    "宜蘭縣": "F-D0047-003",
    "桃園市": "F-D0047-007",
    "新竹縣": "F-D0047-011",
    "苗栗縣": "F-D0047-015",
    "彰化縣": "F-D0047-019",
    "南投縣": "F-D0047-023",
    "雲林縣": "F-D0047-027",
    "嘉義縣": "F-D0047-031",
    "屏東縣": "F-D0047-035",
    "臺東縣": "F-D0047-039",
    "花蓮縣": "F-D0047-043",
    "澎湖縣": "F-D0047-047",
    "基隆市": "F-D0047-051",
    "新竹市": "F-D0047-055",
    "嘉義市": "F-D0047-059",
    "臺北市": "F-D0047-063",
    "高雄市": "F-D0047-067",
    "新北市": "F-D0047-071",
    "臺中市": "F-D0047-075",
    "臺南市": "F-D0047-079",
    "連江縣": "F-D0047-083",
    "金門縣": "F-D0047-087",
}


def get_url(dataset_id: str) -> str:
    """取得完整 API URL"""
    path = ENDPOINTS.get(dataset_id)
    if not path:
        raise ValueError(f"Unknown dataset ID: {dataset_id}")
    return f"{BASE_URL}{path}"


def get_auth_params() -> dict:
    """取得認證用 query params"""
    if not CWA_API_KEY:
        raise RuntimeError("CWA_API_KEY is not set. 請至 https://opendata.cwa.gov.tw/ 申請授權碼。")
    return {"Authorization": CWA_API_KEY}
