# scripts/real_chargers.py
import os, re, requests, pandas as pd
from xml.etree import ElementTree as ET
from dotenv import load_dotenv

load_dotenv()
API_URL = "https://safemap.go.kr/openApiService/data/getChargingStationData1.do"
API_KEY = os.getenv("SAFEMAP_KEY")  # 없으면 None

SIDO_NORMALIZE = {
    "서울": "서울특별시", "부산": "부산광역시", "대구": "대구광역시", "인천": "인천광역시",
    "광주": "광주광역시", "대전": "대전광역시", "울산": "울산광역시", "세종": "세종특별자치시",
    "경기": "경기도", "강원": "강원도", "충북": "충청북도", "충남": "충청남도",
    "전북": "전라북도", "전남": "전라남도", "경북": "경상북도", "경남": "경상남도",
    "제주": "제주특별자치도"
}

def guess_sido(addr: str) -> str:
    """주소에서 시도명 추정(간단 파서)"""
    if not isinstance(addr, str) or not addr.strip():
        return "기타"
    tok = addr.strip().split()[0]
    # 예: '서울특별시' 그대로면 OK, '서울'만 오면 매핑
    for k, v in SIDO_NORMALIZE.items():
        if tok.startswith(v) or tok == v or tok.startswith(k):
            return v
    # 마지막 보호: '시' '도' 붙여보기
    if tok.endswith(("시", "도")):
        return tok
    return tok

def fetch_chargers_dataframe():
    params = {"pageNo": 1, "numOfRows": 20000, "dataType": "XML"}
    if API_KEY:
        params["serviceKey"] = API_KEY

    r = requests.get(API_URL, params=params, timeout=25)
    r.raise_for_status()
    root = ET.fromstring(r.content)
    rows = []
    for item in root.iterfind(".//item"):
        rows.append({
            "statId": item.findtext("statId"),
            "addr": (item.findtext("addr") or "").strip(),
            "lat": item.findtext("lat"),
            "lng": item.findtext("lng")
        })
    df = pd.DataFrame(rows)
    if df.empty:
        return pd.DataFrame(columns=["시도명","충전소수"])
    df["시도명"] = df["addr"].apply(guess_sido)
    agg = df.groupby("시도명")["statId"].nunique().reset_index()
    agg = agg.rename(columns={"statId":"충전소수"})
    return agg