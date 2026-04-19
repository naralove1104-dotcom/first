import streamlit as st
import plotly.graph_objects as go
import pandas as pd

# 앱 제목 설정
st.set_page_config(page_title="탄탄주식 개념원리 자료집", layout="wide")

st.title("📚 탄탄주식 개념원리 자료집 (캔들사전)")
st.markdown("주식 시장의 심리를 읽는 21가지 핵심 캔들 및 패턴 정리")
st.write("---")

# 캔들 데이터 정의 (교수형, 유성형 음봉으로 수정 완료)
candle_data = {
    "단일 캔들 패턴": {
        "장대양봉": {"desc": "매수세가 압도적. 추세 상승의 시작.", "ohlc": [[10, 25, 10, 24]]},
        "장대음봉": {"desc": "매도세가 압도적. 추가 하락 가능성 높음.", "ohlc": [[25, 25, 10, 11]]},
        "양봉 팽이형": {"desc": "몸통이 짧고 위아래 꼬리가 있음. 추세 고민 중.", "ohlc": [[15, 20, 10, 17]]},
        "음봉 팽이형": {"desc": "하락세 중 잠시 멈춤 또는 눈치보기.", "ohlc": [[17, 22, 12, 15]]},
        "망치형": {"desc": "바닥권에서 강력한 저점 매수세 유입.", "ohlc": [[15, 16, 5, 16]]},
        "역망치형": {"desc": "바닥권에서 매수세 테스트. 반등 준비.", "ohlc": [[10, 20, 10, 12]]},
        # 시가가 높고 종가가 낮은 음봉 형태로 데이터 수정
        "교수형": {"desc": "고점권에서 나타나는 긴 밑꼬리 음봉. 누군가 물량을 털고 있다는 급락 위험 신호.", "ohlc": [[26, 26, 15, 24]]},
        "유성형": {"desc": "고점에서 윗꼬리가 길게 달린 음봉. 매수세가 실패하고 매도세가 장악한 하락 전환 가능성.", "ohlc": [[22, 30, 20, 20]]},
        "십자형(도지)": {"desc": "매수/매도 팽팽. 변곡점 암시.", "ohlc": [[20, 25, 15, 20]]},
        "잠자리형": {"desc": "시가와 종가가 고점. 상승세 강력.", "ohlc": [[25, 25, 10, 25]]},
        "비석형": {"desc": "시가와 종가가 저점. 하락 압력 가중.", "ohlc": [[10, 25, 10, 10]]},
    },
    "복합 패턴 (추세 전환)": {
        "상승장악형": {"desc": "이전 음봉을 양봉이 완전히 감싸며 상승 전환.", "ohlc": [[15, 16, 12, 13], [12, 20, 11, 19]]},
        "하락장악형": {"desc": "이전 양봉을 음봉이 감싸며 하락 전환.", "ohlc": [[15, 18, 14, 17], [18, 19, 10, 11]]},
        "상승잉태형": {"desc": "음봉 몸통 안에 작은 양봉. 하락 멈춤 신호.", "ohlc": [[20, 21, 10, 11], [13, 16, 13, 15]]},
        "하락잉태형": {"desc": "양봉 몸통 안에 작은 음봉. 상승 에너지 소진.", "ohlc": [[10, 21, 10, 20], [17, 18, 14, 15]]},
        "관통형": {"desc": "음봉의 50% 이상을 양봉이 뚫고 올라옴.", "ohlc": [[20, 21, 10, 11], [9, 17, 8, 16]]},
        "흑운형": {"desc": "양봉의 50% 이하로 음봉이 파고 내려옴.", "ohlc": [[10, 21, 9, 20], [22, 23, 14, 15]]},
        "샛별형": {"desc": "음봉-도지-양봉 순. 강력한 바닥 탈출.", "ohlc": [[25, 26, 15, 16], [14, 15, 12, 13], [14, 24, 13, 23]]},
        "석별형": {"desc": "양봉-도지-음봉 순. 하락 반전의 정석.", "ohlc": [[10, 21, 9, 20], [22, 23, 21, 22], [21, 22, 12, 13]]},
        "적삼병": {"desc": "양봉 3개가 나란히. 강력한 상승 추세.", "ohlc": [[10, 15, 10, 14], [14, 19, 14, 18], [18, 23, 18, 22]]},
        "흑삼병": {"desc": "음봉 3개가 나란히. 공포의 하락 추세.", "ohlc": [[22, 22, 17, 18], [18, 18, 13, 14], [14, 14, 9, 10]]},
    }
}

# 사이드바 구성
st.sidebar.header("패턴 카테고리")
category = st.sidebar.selectbox("종류 선택", list(candle_data.keys()))
pattern_name = st.sidebar.radio("패턴 이름", list(candle_data[category].keys()))

# 선택된 데이터 출력
data = candle_data[category][pattern_name]

col1, col2 = st.columns([1.5, 1])

with col1:
    # 차트 그리기
    df = pd.DataFrame(data['ohlc'], columns=['Open', 'High', 'Low', 'Close'])
    df['Time'] = [f"Day {i+1}" for i in range(len(df))]
    
    fig = go.Figure(data=[go.Candlestick(
        x=df['Time'], open=df['Open'], high=df['High'], low=df['Low'], close=df['Close'],
        increasing_line_color='red', decreasing_line_color='blue'
    )])
    fig.update_layout(xaxis_rangeslider_visible=False, height=500, title=f"{pattern_name} 예시 차트")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader(f"🔍 {pattern_name}의 의미")
    st.info(data['desc'])
    
    st.markdown("### 💡 전문가의 조언")
    if "상승" in pattern_name or "양봉" in pattern_name or "샛별" in pattern_name or "적삼병" in pattern_name or "망치" in pattern_name:
        st.success("거래량이 동반된다면 강력한 매수 신호로 해석합니다. 바닥권에서의 출현은 긍정적입니다.")
    elif "하락" in pattern_name or "음봉" in pattern_name or "석별" in pattern_name or "흑삼병" in pattern_name or "교수" in pattern_name or "유성" in pattern_name:
        st.error("고점권에서 출현 시 비중 축소 및 철저한 리스크 관리가 필요한 시점입니다.")
    else:
        st.warning("전후 캔들의 움직임을 보고 방향성을 확인해야 합니다.")

st.caption("제작: 탄탄주식 교육팀 | 본 자료는 참고용이며 투자 판단의 최종 책임은 본인에게 있습니다.")