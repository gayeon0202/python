from flask import Flask, render_template, request, send_file
import os
import io
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # 서버 렌더링
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.dirname(__file__))
DATA_PATH = os.path.join(BASE, "data", "vehicle_data.csv")

app = Flask(__name__)

# --- 데이터 로드 & 캐시 -------------------------------------------------------
_df_cache = None

def load_df():
    global _df_cache
    if _df_cache is None:
        df = pd.read_csv(DATA_PATH)
        df["친환경합계"] = df["전기차"] + df["하이브리드"] + df["수소차"]
        df["친환경비율(%)"] = df["친환경합계"] / df["총등록대수"] * 100
        df["충전소당전기차"] = df["전기차"] / df["충전소수"].replace(0, 1)
        _df_cache = df
    return _df_cache

# --- 유틸: 한글 폰트 ----------------------------------------------------------
try:
    plt.rcParams['font.family'] = 'Malgun Gothic'  
    plt.rcParams['axes.unicode_minus'] = False
except Exception:
    pass

# --- 라우트: 홈 ---------------------------------------------------------------
@app.route("/")
def index():
    df = load_df()
    years = sorted(df["연도"].unique())
    regions = sorted(df["시도명"].unique())

    # 쿼리 파라미터 (기본값: 최신연도, 전체)
    year = request.args.get("year", default=str(max(years)))
    region = request.args.get("region", default="전체")

    return render_template(
        "index.html",
        years=years,
        regions=["전체"] + regions,
        year=year,
        region=region,
    )

# --- 동적 차트 엔드포인트 -----------------------------------------------------

def _fig_to_png_bytes(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight', dpi=150)
    plt.close(fig)
    buf.seek(0)
    return buf

@app.route("/plot/total_by_year.png")
def plot_total_by_year():
    df = load_df()
    fig, ax = plt.subplots(figsize=(6,3.2))
    s = df.groupby("연도")["총등록대수"].sum()
    ax.plot(s.index, s.values, marker="o")
    ax.set_title("전국 연도별 자동차 등록 추이")
    ax.set_xlabel("연도"); ax.set_ylabel("대수")
    return send_file(_fig_to_png_bytes(fig), mimetype='image/png')

@app.route("/plot/eco_share_by_year.png")
def plot_eco_share_by_year():
    df = load_df()
    region = request.args.get("region", default="전체")
    if region != "전체":
        df = df[df["시도명"] == region]
    
    g = df.groupby("연도").agg({"친환경합계": "sum", "총등록대수": "sum"})
    share = (g["친환경합계"] / g["총등록대수"]) * 100

    fig, ax = plt.subplots(figsize=(6,3.2))
    ax.plot(share.index, share.values, marker="o")
    title = f"{region} 연도별 친환경차 비중(%)" if region != "전체" else "연도별 친환경차 비중(%)"
    ax.set_title(title)
    ax.set_xlabel("연도"); ax.set_ylabel("비중(%)")
    return send_file(_fig_to_png_bytes(fig), mimetype='image/png')

@app.route("/plot/region_rank_eco.png")
def plot_region_rank_eco():
    df = load_df()
    year = request.args.get("year", default=str(df["연도"].max()))
    year = int(year)
    cur = df[df["연도"] == year].copy()
    top10 = cur.sort_values("친환경비율(%)", ascending=False).head(10)
    fig, ax = plt.subplots(figsize=(6.4,4))
    ax.barh(top10["시도명"], top10["친환경비율(%)"]) 
    ax.invert_yaxis()
    ax.set_title(f"{year}년 시도별 친환경차 비율 Top 10")
    ax.set_xlabel("비율(%)")
    return send_file(_fig_to_png_bytes(fig), mimetype='image/png')

@app.route("/plot/ev_per_charger.png")

def plot_ev_per_charger():
    df = load_df()
    year = request.args.get("year", default=str(df["연도"].max()))
    year = int(year)
    cur = df[df["연도"] == year].copy()
    top10 = cur.sort_values("충전소당전기차", ascending=False).head(10)
    fig, ax = plt.subplots(figsize=(6.4,4))
    ax.barh(top10["시도명"], top10["충전소당전기차"]) 
    ax.invert_yaxis()
    ax.set_title(f"{year}년 '충전소당 전기차' Top 10")
    ax.set_xlabel("전기차 / 충전소")
    return send_file(_fig_to_png_bytes(fig), mimetype='image/png')

@app.route("/plot/region_trend.png")

def plot_region_trend():
    df = load_df()
    region = request.args.get("region")
    metric = request.args.get("metric", default="친환경비율(%)")
    if not region or region == "전체":
        # 전국 평균 시계열
        g = df.groupby("연도").agg({"친환경합계":"sum", "총등록대수":"sum"})
        s = (g["친환경합계"]/g["총등록대수"]) * 100 if metric == "친환경비율(%)" else g["총등록대수"]
        title = f"전국 {metric} 추이"
    else:
        cur = df[df["시도명"] == region].groupby("연도").sum(numeric_only=True)
        s = cur[metric]
        title = f"{region} {metric} 추이"

    fig, ax = plt.subplots(figsize=(6.4,3.2))
    ax.plot(s.index, s.values, marker="o")
    ax.set_title(title)
    ax.set_xlabel("연도"); ax.set_ylabel(metric)
    return send_file(_fig_to_png_bytes(fig), mimetype='image/png')

if __name__ == "__main__":
    app.run(debug=True)
