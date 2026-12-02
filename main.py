import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(layout="wide")

st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at center, #FFFFFF 50%, #FF85A1 100%) !important;
}
.block-container {
    max-width: 1400px;
    padding-top: 2rem;
}
</style>
""", unsafe_allow_html=True)

st.markdown("### 👘 유카타 분석 (2021·2025)")

e = {
    "20대": "🐰",
    "30대": "🐱",
    "40대": "🐻",
    "50대": "🦊",
    "60대": "🐼"
}

# 2021년 색상 데이터
d1 = pd.DataFrame({
    "항목": ["남색","검정","보라","핑크","하늘","파랑","빨강","흰색","초록"],
    "20대": [8,5,3,8,7,4,5,2,1],
    "30대": [12,7,6,6,5,5,4,2,2],
    "40대": [10,6,6,4,4,4,3,2,2],
    "50대": [7,4,4,2,2,2,2,1,1],
    "60대": [4,2,3,1,1,1,1,0,1]
})

# 2025년 색상 데이터
d3 = pd.DataFrame({
    "항목": ["남색","검정","파랑","하늘","보라","흰색","초록","핑크","빨강"],
    "20대": [14,7,6,7,3,5,2,4,2],
    "30대": [18,8,7,6,5,4,3,2,1],
    "40대": [16,6,6,4,5,3,2,1,1],
    "50대": [11,4,4,2,3,1,1,0,0],
    "60대": [7,2,2,1,2,1,1,0,0]
})

# 연령대 선택
s = st.sidebar.multiselect(
    "연령대 선택",
    ["20대", "30대", "40대", "50대", "60대"],
    default=["20대", "30대", "40대", "50대", "60대"]
)


def plot(df, title, cols):

    t = df.copy()
    t["합계"] = t[cols].sum(axis=1)
    t = t.sort_values("합계", ascending=False)

    ml = t.melt(
        ["항목", "합계"],
        cols,
        "연령대",
        "수치"
    )

    mx = max(ml["수치"].max(), 1)

    ml["띠"] = ml.apply(
        lambda r: e[r["연령대"]] * int(round(r["수치"] * (85 / mx))),
        axis=1
    )

    b = alt.Chart(ml).encode(
        x=alt.X(
            "수치:Q",
            scale=alt.Scale(domain=[0, mx])
        ),
        y=alt.Y(
            "항목:N",
            sort=t["항목"].tolist(),
            scale=alt.Scale(paddingInner=0.35)
        ),
        yOffset=alt.YOffset(
            "연령대:N",
            sort=cols,
            scale=alt.Scale(padding=0.25)
        )
    )

    tp = b.mark_bar(
        size=14,
        opacity=0.65,
        stroke="#fff",
        strokeDash=[3, 2]
    ).encode(
        color=alt.Color(
            "연령대:N",
            scale=alt.Scale(
                domain=cols,
                range=[
                    "#FF9AA2",
                    "#FFDAC1",
                    "#B5EAD7",
                    "#C7CEEA",
                    "#E2F0CB"
                ][:len(cols)]
            )
        )
    )

    tx = b.mark_text(
        align="right",
        dx=-2,
        size=11,
        baseline="middle"
    ).encode(
        x="수치:Q",
        text="띠:N"
    )

    # 그래프 전체 너비 사용
    st.altair_chart(
        (tp + tx).properties(
            title=title,
            height=650,
            background="transparent"
        ).interactive(),
        use_container_width=True
    )

    # 그래프 아래 표
    st.dataframe(
        t[["항목", "합계"] + cols],
        hide_index=True,
        use_container_width=True
    )

    st.divider()


if s:

    # 2021년 그래프
    plot(d1, "2021년 유카타 색상", s)

    # 2025년 그래프
    plot(d3, "2025년 유카타 색상", s)

else:
    st.info("왼쪽에서 연령대를 하나 이상 선택해 주세요.")
