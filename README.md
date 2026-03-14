# 📟 Binnary Pong Ping: 가전 데이터 바이너리 파싱 프로젝트

이 프로젝트는 가전제품(냉장고, 세탁기, 에어컨)에서 발생하는 저수준 바이너리 데이터를 수신하여 파싱하고, 이를 실시간으로 시각화하는 모니터링 시스템입니다.

## 🏗️ 시스템 아키텍처 (Architecture)

```mermaid
flowchart LR

    E[Device Emulator] -->|"바이너리 데이터 (octet-stream)"| A("AI HUB / FastAPI")
    A -->|"파싱된 JSON 결과"| D[Streamlit Dashboard]
```

## 📂 프로젝트 구조 (Structure)
- `src/binnary_pong_ping/`
    - `parser/`: 바이너리 데이터를 파이썬 객체로 변환 (struct 활용)
    - `emulator/`: 가전 상태를 바이너리로 패킹 및 시뮬레이션
    - `api/`: FastAPI 기반의 데이터 수신 및 파싱 중계 서버
    - `dashboard/`: Streamlit 기반 실시간 시각화 대시보드
- `DOCS/`: 각 마일스톤별 상세 기록 및 프로토콜 규격서

## 🚀 실행 방법 (How to Run)

본 프로젝트는 **독립적인 세 개의 컴포넌트**로 구성됩니다. 순서대로 실행해 보세요.

### 1. 환경 준비
```bash
uv sync
```

### 2. FastAPI 서버 실행 (Terminal 1)
바이너리 데이터를 받아 파싱해주는 엔진 역할을 합니다.
```bash
uv run fastapi dev src/binnary_pong_ping/api/main.py
```
*서버는 기본적으로 `http://localhost:8000`에서 동작합니다.*

### 3. 에뮬레이터 데이터 전송 (Terminal 2)
가상의 가전제품 데이터를 생성하여 API로 전송합니다. (냉장고, 세탁기, 에어컨 중 선택 가능)
```bash
uv run python src/binnary_pong_ping/emulator/run.py 냉장고
```
*터미널에서 전송 로그가 실시간으로 찍히는 것을 확인할 수 있습니다.*

### 4. Streamlit 대시보드 실행 (Terminal 3)
API를 통해 파싱된 데이터를 웹 UI에서 시각화합니다.
```bash
uv run streamlit run src/binnary_pong_ping/dashboard/app.py
```
*브라우저에서 `http://localhost:8501`로 접속 가능합니다.*

## 🛠️ 기술 스택
- **Language:** Python 3.13+
- **Build Tool:** `uv`
- **Backend:** FastAPI
- **Visualization:** Streamlit, Plotly
- **Data Handling:** `struct` (Binary Packing/Unpacking)

---
*학습 목적으로 제작된 프로젝트이며, 각 마일스톤의 상세 내용은 `DOCS/` 폴더를 참고하세요.*
