import streamlit as st
import requests
import time
import pandas as pd
import plotly.express as px

# 설정
BASE_URL = "http://localhost:8000"

st.set_page_config(page_title="Binnary Pong Dashboard", layout="wide")
st.title("📟 가전제품 실시간 바이너리 데이터 모니터링")

# 세션 상태 초기화 (이력 저장용)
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
    st.subheader("현재 상태 (Live)")
    status_placeholder = st.empty()

with col2:
    st.subheader("데이터 이력 (History)")
    chart_placeholder = st.empty()

# 데이터 수집 루프 (API에서 데이터 가져오기)
while True:
    try:
        # 1. API로부터 최신 파싱 데이터 조회 (에뮬레이터가 보낸 데이터)
        response = requests.get(f"{BASE_URL}/latest-data/{device_type}")
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get("status") == "no_data":
                status_placeholder.info(f"💡 {device_name} 에뮬레이터에서 데이터를 전송 중이지 않습니다.")
            else:
                payload = data["payload"]
                
                # 2. 이력 저장 (최근 20개)
                timestamp = time.strftime("%H:%M:%S")
                # 중복 데이터 방지 (마지막 데이터와 다를 경우에만 저장)
                if not st.session_state.history or st.session_state.history[-1].get("timestamp") != timestamp:
                    payload["timestamp"] = timestamp
                    st.session_state.history.append(payload)
                    if len(st.session_state.history) > 20:
                        st.session_state.history.pop(0)
                
                df = pd.DataFrame(st.session_state.history)

                # 3. 현재 상태 위젯 업데이트
                with status_placeholder.container():
                    st.info(f"✅ {device_name} 데이터 수신 중...")
                    if device_name == "냉장고":
                        c1, c2 = st.columns(2)
                        c1.metric("냉장실 온도", f"{payload['fridge_temp']}℃")
                        c2.metric("냉동실 온도", f"{payload['freezer_temp']}℃")
                        st.write(f"🚪 문 상태: {'🔴 열림' if payload['door_open'] else '🟢 닫힘'}")
                    
                    elif device_name == "세탁기":
                        st.metric("현재 회전수 (RPM)", f"{payload['spin_speed']} RPM")
                        st.write(f"🧺 상태: {'▶️ 동작 중' if payload['is_running'] else '⏸️ 대기 중'}")

                    elif device_name == "에어컨":
                        c1, c2 = st.columns(2)
                        c1.metric("설정 온도", f"{payload['set_temp']}℃")
                        c2.metric("현재 온도", f"{payload['current_temp']}℃")
                        st.write(f"❄️ 모드: {['냉방', '제습', '송풍', '난방'][payload['mode']]}")

                # 4. 차트 업데이트
                with chart_placeholder:
                    if device_name == "냉장고":
                        fig = px.line(df, x="timestamp", y=["fridge_temp", "freezer_temp"], title="냉장/냉동 온도 추이")
                        st.plotly_chart(fig, use_container_width=True)
                    elif device_name == "세탁기":
                        fig = px.bar(df, x="timestamp", y="spin_speed", title="RPM 변화")
                        st.plotly_chart(fig, use_container_width=True)
                    elif device_name == "에어컨":
                        fig = px.line(df, x="timestamp", y="current_temp", title="실내 온도 추이")
                        st.plotly_chart(fig, use_container_width=True)
        else:
            st.error(f"API 오류: {response.text}")
            
    except requests.exceptions.ConnectionError:
        st.warning("⚠️ FastAPI 서버가 실행 중이 아닙니다. 서버를 먼저 실행해 주세요.")
    
    time.sleep(interval)
    # Streamlit은 무한루프 안에서 자동으로 화면을 갱신합니다.
