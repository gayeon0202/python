#(지역별 가중치 + 연도별 증가 반영)
import pandas as pd
import numpy as np
import os

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "data", "vehicle_data.csv")

regions = [
    "서울특별시","부산광역시","대구광역시","인천광역시","광주광역시","대전광역시",
    "울산광역시","세종특별자치시","경기도","강원도","충청북도","충청남도",
    "전라북도","전라남도","경상북도","경상남도","제주특별자치도"
]
years = list(range(2015, 2025))

# 전기차/친환경차 친화도 (인프라, 정책, 인구밀도 고려한 가중치 느낌)
region_factor = {
    "서울특별시": 1.08, "부산광역시": 0.98, "대구광역시": 0.95, "인천광역시": 1.00,
    "광주광역시": 0.92, "대전광역시": 0.94, "울산광역시": 1.06, "세종특별자치시": 1.15,
    "경기도": 1.10, "강원도": 0.85, "충청북도": 0.90, "충청남도": 0.93,
    "전라북도": 0.88, "전라남도": 0.86, "경상북도": 0.90, "경상남도": 0.95,
    "제주특별자치도": 1.30
}

np.random.seed(123)
rows = []

for region in regions:
    factor = region_factor.get(region, 1.0)

    # 지역별 총등록대수 기본 규모
    if region in ["서울특별시", "경기도", "인천광역시"]:
        base_total = np.random.randint(1_800_000, 3_500_000)
    elif region in ["부산광역시", "대구광역시", "울산광역시", "광주광역시", "대전광역시"]:
        base_total = np.random.randint(700_000, 2_000_000)
    elif region == "세종특별자치시":
        base_total = np.random.randint(100_000, 300_000)
    else:
        base_total = np.random.randint(300_000, 1_200_000)

    for year in years:
        # 연도별 총등록대수 증가(약간의 잡음 포함)
        growth_units = np.random.randint(20_000, 60_000)
        total = int(base_total + (year - 2015) * growth_units * (0.95 + 0.1*np.random.rand()))

        # 연도 진행 스케일 (2015→2024: 0→1)
        t = (year - 2015) / 9.0

        # 친환경차 비율(전기/하이브리드/수소): 지역 가중치 + 약간의 잡음
        ev_ratio       = (0.002 + 0.035 * t) * factor * (0.95 + 0.1*np.random.rand())
        hybrid_ratio   = (0.010 + 0.050 * t) * (0.9 + 0.2*np.random.rand()) * (0.9 + 0.2*factor)
        hydrogen_ratio = (0.00008 + 0.0012 * t) * (0.8 + 0.4*np.random.rand())

        # 합계 상한(과도 증가 방지)
        max_eco_ratio = 0.25
        eco_sum = ev_ratio + hybrid_ratio + hydrogen_ratio
        if eco_sum > max_eco_ratio:
            scale = max_eco_ratio / eco_sum
            ev_ratio *= scale; hybrid_ratio *= scale; hydrogen_ratio *= scale

        ev       = int(total * ev_ratio)
        hybrid   = int(total * hybrid_ratio)
        hydrogen = int(total * hydrogen_ratio)

        # 충전소 수: 지역 가중치 + 연도 증가 + 잡음
        chargers_base = 120 if region in ["서울특별시","경기도","인천광역시"] else 60
        chargers = int((chargers_base * (1 + 1.8*t) * (0.85 + 0.3*np.random.rand())) * (0.9 + 0.2*factor))
        chargers = max(chargers, 10)

        rows.append([year, region, total, ev, hybrid, hydrogen, chargers])

df = pd.DataFrame(rows, columns=["연도","시도명","총등록대수","전기차","하이브리드","수소차","충전소수"])
os.makedirs(os.path.join(BASE, "data"), exist_ok=True)
df.to_csv(OUT, index=False, encoding="utf-8-sig")
print("✅ 생성 완료 →", OUT)