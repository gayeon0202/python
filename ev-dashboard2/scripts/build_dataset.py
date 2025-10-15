# scripts/build_dataset.py
import os, pandas as pd
from scripts.real_chargers import fetch_chargers_dataframe
from scripts.load_molit_register import load_molit_register

BASE = os.path.dirname(os.path.dirname(__file__))
EXCEL_PATH = os.path.join(BASE, "data", "molit_sido_register_2024.xlsx")  # 파일명 맞춰주세요
OUT_CSV = os.path.join(BASE, "data", "vehicle_data_real.csv")

def build_dataset():
    # 1) 분모: 등록대수(통계누리) - 2024년 예시
    total = load_molit_register(EXCEL_PATH)
    latest_year = int(total["연도"].max())
    total_latest = total[total["연도"] == latest_year].copy()

    # 2) 인프라: 충전소(세이프맵)
    chargers = fetch_chargers_dataframe()

    # 3) 병합
    df = total_latest.merge(chargers, on="시도명", how="left")
    df["충전소수"] = df["충전소수"].fillna(0).astype(int)

    # 아직 전기차/하이브리드/수소 대수는 없음 -> 추후 보강
    df["전기차"] = None
    df["하이브리드"] = None
    df["수소차"] = None

    # 친환경비율(%)은 전기차/하이브리드/수소를 채운 뒤 계산 (일단 보류)
    df.to_csv(OUT_CSV, index=False, encoding="utf-8-sig")
    print("✅ 생성 완료 →", OUT_CSV)

if __name__ == "__main__":
    build_dataset()