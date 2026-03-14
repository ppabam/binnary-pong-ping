import streamlit as st
import requests
import time
import pandas as pd
import plotly.express as px
from plotly.subplots import make_subplots
import plotly.graph_objects as go

# 설정
BASE_URL = "http://localhost:8000"

st.set_page_config(page_title="Binnary Pong AI Diagnostics", layout="wide")
st.title("📟 가전제품 지능형 진단 모니터링 (AI)")

# 세션 상태 초기화
if "history" not in st.session_state:
    st.session_state.history = []

# 사이드바 설정
st.sidebar.header("모니터링 설정")
device_name = st.sidebar.selectbox("대상 기기", ["냉장고", "세탁기", "에어컨"])
device_mapping = {"냉장고": 0x01, "세탁기": 0x02, "에어컨": 0x03}
device_type = device_mapping[device_name]
interval = st.sidebar.slider("업데이트 간격 (초)", 0.5, 5.0, 1.0)

# 실시간 시각화 영역
col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("현재 상태 및 AI 진단")
    status_placeholder = st.empty()

with col2:
    st.subheader("데이터 및 이상 탐지 분석 (Charts)")
    chart_placeholder = st.empty()

# 데이터 수집 루프
while True:
    try:
        response = requests.get(f"{BASE_URL}/latest-data/{device_type}")
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get("status") == "no_data":
                status_placeholder.info(f"💡 {device_name} 에뮬레이터에서 데이터를 전송 중이지 않습니다.")
            else:
                payload = data["payload"]
                diagnostics = data.get("diagnostics", {})
                
                # 이력 저장
                timestamp = time.strftime("%H:%M:%S")
                if not st.session_state.history or st.session_state.history[-1].get("timestamp") != timestamp:
                    history_entry = payload.copy()
                    history_entry["timestamp"] = timestamp
                    history_entry["is_anomaly"] = diagnostics.get("is_anomaly", False)
                    history_entry["anomaly_score"] = diagnostics.get("score", 0.0)
                    
                    st.session_state.history.append(history_entry)
                    if len(st.session_state.history) > 30:
                        st.session_state.history.pop(0)
                
                df = pd.DataFrame(st.session_state.history)

                # 3. 현재 상태 및 AI 진단 위젯 업데이트
                with status_placeholder.container():
                    # AI 진단 결과 표시
                    if diagnostics.get("is_anomaly"):
                        st.error(f"🚨 {diagnostics.get('message')}")
                    else:
                        st.success(f"✔️ {diagnostics.get('message')}")
                    
                    st.write(f"📊 **이상 점수 (Anomaly Score):** `{diagnostics.get('score', 0.0):.4f}`")
                    st.caption("(음수가 낮을수록 이상 패턴일 확률이 높음)")

                    st.divider()

                    if device_name == "냉장고":
                        c1, c2 = st.columns(2)
                        c1.metric("냉장실 온도", f"{payload['fridge_temp']}℃")
                        c2.metric("냉동실 온도", f"{payload['freezer_temp']}℃")
                    elif device_name == "세탁기":
                        st.metric("현재 회전수 (RPM)", f"{payload['spin_speed']} RPM")
                    elif device_name == "에어컨":
                        c1, c2 = st.columns(2)
                        c1.metric("설정 온도", f"{payload['set_temp']}℃")
                        c2.metric("현재 온도", f"{payload['current_temp']}℃")

                # 4. 차트 업데이트 (가전 데이터 + 이상 징후 지수)
                with chart_placeholder:
                    # 2개의 서브플롯 생성 (상: 가전 데이터, 하: 이상 탐지 점수)
                    fig = make_subplots(rows=2, cols=1, shared_xaxes=True, 
                                        vertical_spacing=0.1,
                                        subplot_titles=(f"{device_name} 데이터 변화", "AI 이상 탐지 점수 추이"))

                    # 상단 차트: 가전 데이터
                    if device_name == "냉장고":
                        fig.add_trace(go.Scatter(x=df["timestamp"], y=df["fridge_temp"], name="냉장실 온도"), row=1, col=1)
                        fig.add_trace(go.Scatter(x=df["timestamp"], y=df["freezer_temp"], name="냉동실 온도"), row=1, col=1)
                    elif device_name == "세탁기":
                        fig.add_trace(go.Bar(x=df["timestamp"], y=df["spin_speed"], name="RPM"), row=1, col=1)
                    elif device_name == "에어컨":
                        fig.add_trace(go.Scatter(x=df["timestamp"], y=df["current_temp"], name="현재 온도"), row=1, col=1)

                    # 하단 차트: 이상 탐지 점수
                    fig.add_trace(go.Scatter(x=df["timestamp"], y=df["anomaly_score"], name="이상 점수", 
                                             line=dict(color='orange')), row=2, col=1)
                    
                    # 이상 발생 시점에 빨간 점 표시 (하단 차트)
                    anomalies = df[df["is_anomaly"] == True]
                    if not anomalies.empty:
                        fig.add_trace(go.Scatter(x=anomalies["timestamp"], y=anomalies["anomaly_score"], 
                                                 mode='markers', name='이상 발생', 
                                                 marker=dict(color='red', size=10)), row=2, col=1)
                    
                    fig.update_layout(height=600, showlegend=True, margin=dict(t=50, b=50))
                    st.plotly_chart(fig, use_container_width=True)

        else:
            st.error(f"API 오류: {response.text}")
            
    except requests.exceptions.ConnectionError:
        st.warning("⚠️ FastAPI 서버가 실행 중이 아닙니다.")
    
    time.sleep(interval)
