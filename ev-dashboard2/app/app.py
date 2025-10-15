from flask import Flask, render_template, send_file, request
import os, io, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.dirname(__file__))
DATA_REAL = os.path.join(BASE, "data", "vehicle_data_real.csv")

app = Flask(__name__)
app.config["TEMPLATES_AUTO_RELOAD"] = True

def _fig_to_png_bytes(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight", dpi=150)
    plt.close(fig); buf.seek(0)
    return buf

def load_real_df():
    if not os.path.exists(DATA_REAL):
        return pd.DataFrame(columns=["시도명","총등록대수","충전소수"])
    df = pd.read_csv(DATA_REAL)
    return df

@app.route("/")
def index():
    df = load_real_df()
    regions = ["전체"] + sorted(df["시도명"].dropna().unique().tolist())
    region = request.args.get("region", default="전체")
    return render_template("index.html", region=region, regions=regions)

@app.route("/plot/real/chargers_top10.png")
def plot_real_chargers_top10():
    df = load_real_df()
    if df.empty:
        fig, ax = plt.subplots(figsize=(6.4,4))
        ax.text(0.5,0.5,"데이터 없음\n(먼저 build_dataset 실행)", ha="center", va="center")
        return send_file(_fig_to_png_bytes(fig), mimetype="image/png")
    top = df.sort_values("충전소수", ascending=False).head(10)
    fig, ax = plt.subplots(figsize=(6.4,4))
    ax.barh(top["시도명"][::-1], top["충전소수"][::-1])
    ax.set_title("시도별 전기차 충전소 수 Top10 (실데이터)")
    ax.set_xlabel("충전소 수")
    return send_file(_fig_to_png_bytes(fig), mimetype="image/png")

@app.route("/plot/real/register_top10.png")
def plot_real_register_top10():
    df = load_real_df()
    if df.empty or "총등록대수" not in df:
        fig, ax = plt.subplots(figsize=(6.4,4))
        ax.text(0.5,0.5,"등록대수 데이터 없음", ha="center", va="center")
        return send_file(_fig_to_png_bytes(fig), mimetype="image/png")
    top = df.sort_values("총등록대수", ascending=False).head(10)
    fig, ax = plt.subplots(figsize=(6.4,4))
    ax.barh(top["시도명"][::-1], top["총등록대수"][::-1])
    ax.set_title("시도별 자동차 등록대수 Top10 (실데이터)")
    ax.set_xlabel("등록대수")
    return send_file(_fig_to_png_bytes(fig), mimetype="image/png")

if __name__ == "__main__":
    # 한글 폰트(윈도우 기준)
    try:
        plt.rcParams["font.family"] = "Malgun Gothic"
        plt.rcParams["axes.unicode_minus"] = False
    except Exception:
        pass
    app.run(debug=True)