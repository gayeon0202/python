# scripts/load_molit_register.py
import pandas as pd

def load_molit_register(excel_path: str) -> pd.DataFrame:
    """
    통계누리 '시도별 자동차등록대수' 엑셀을 연도별 wide→long 형태로 변환.
    결과: [연도, 시도명, 총등록대수]
    """
    df = pd.read_excel(excel_path, header=0)
    # 1️⃣ 첫 열은 '시도' (지역명), 나머지는 각 연도별 등록대수
    df = df.rename(columns={df.columns[0]: "시도명"})

    # 2️⃣ Wide → Long 변환 (열 이름 중 숫자인 것만 연도로 인식)
    value_cols = [c for c in df.columns if str(c).isdigit()]
    df_long = df.melt(id_vars=["시도명"], value_vars=value_cols,
                      var_name="연도", value_name="총등록대수")

    # 3️⃣ 전처리: 불필요한 행 제거
    df_long = df_long[df_long["시도명"].notna()]
    df_long = df_long[~df_long["시도명"].astype(str).str.contains("합계|전국|계")]
    df_long["연도"] = pd.to_numeric(df_long["연도"], errors="coerce")
    df_long["총등록대수"] = (
        df_long["총등록대수"].astype(str).str.replace(",", "").astype(float)
    )
    return df_long[["연도", "시도명", "총등록대수"]]