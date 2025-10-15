import os
import pandas as pd
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.dirname(__file__))
DATA_PATH = os.path.join(BASE, "data", "vehicle_data.csv")
CHART_DIR = os.path.join(BASE, "app", "static", "charts")
os.makedirs(CHART_DIR, exist_ok=True)

# 한글 폰트 (Windows - 맑은 고딕)
import matplotlib
try:
    matplotlib.rcParams['font.family'] = 'Malgun Gothic'
    matplotlib.rcParams['axes.unicode_minus'] = False
except Exception:
    pass

df = pd.read_csv(DATA_PATH)

# 파생 지표
df["친환경합계"] = df["전기차"] + df["하이브리드"] + df["수소차"]
df["친환경비율(%)"] = df["친환경합계"] / df["총등록대수"] * 100
df["충전소당전기차"] = df["전기차"] / df["충전소수"].replace(0, 1)

# 1) 전국 연도별 총등록대수 추이
total_by_year = df.groupby("연도")["총등록대수"].sum()
plt.figure(figsize=(8,4))
total_by_year.plot(marker="o")
plt.title("전국 연도별 자동차 등록 추이")
plt.xlabel("연도"); plt.ylabel("대수")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "total_by_year.png"))
plt.close()

# 2) 연도별 친환경차 비중(%) 추이
eco_share_by_year = (df.groupby("연도")["친환경합계"].sum() /
                     df.groupby("연도")["총등록대수"].sum()) * 100
plt.figure(figsize=(8,4))
eco_share_by_year.plot(marker="o")
plt.title("연도별 친환경차 비중(%)")
plt.xlabel("연도"); plt.ylabel("비중(%)")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "eco_share_by_year.png"))
plt.close()

# 3) 시도별 친환경차 비율 TOP 10 (마지막 연도)
latest = df["연도"].max()
cur = df[df["연도"] == latest].copy()
top10 = cur.sort_values("친환경비율(%)", ascending=False).head(10)
plt.figure(figsize=(8,5))
plt.barh(top10["시도명"], top10["친환경비율(%)"])
plt.gca().invert_yaxis()
plt.title(f"{latest}년 시도별 친환경차 비율 Top 10")
plt.xlabel("비율(%)")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "top10_eco_share_region.png"))
plt.close()

# 4) 시도별 충전소당 전기차 (혼잡도 지표 느낌)
top10_load = cur.sort_values("충전소당전기차", ascending=False).head(10)
plt.figure(figsize=(8,5))
plt.barh(top10_load["시도명"], top10_load["충전소당전기차"])
plt.gca().invert_yaxis()
plt.title(f"{latest}년 시도별 '충전소당 전기차' Top 10")
plt.xlabel("전기차 / 충전소")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "top10_ev_per_charger.png"))
plt.close()

print("✅ 그래프 생성 완료:", CHART_DIR)