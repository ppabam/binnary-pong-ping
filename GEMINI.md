# GEMINI.md - 프로젝트 헌장 및 협업 가이드 (v1.1.0)

이 파일은 `binnary-pong-ping` 프로젝트의 진행 상황, 기술 표준, 그리고 미래의 협업자를 위한 가이드를 정의합니다.

---

## 🚀 프로젝트 개요: binnary-pong-ping
- **목표:** 가전제품(냉장고, 세탁기, 에어컨)의 저수준 바이너리 데이터를 수신하여 실시간 파싱, AI 진단, 그리고 메달리온 아키텍처 기반의 데이터 레이크를 구축하는 엔드투엔드 시스템 구현.
- **핵심 가치:** 
    - 바이너리 원리(Endian, Bitwise) 습득
    - 고성능 파이썬 코딩 (struct.Struct 최적화)
    - 데이터 엔지니어링 실무 (Medallion Architecture, Parquet)
    - 지능형 모니터링 (Anomaly Detection)

## 🛠 기술 스택
- **언어:** Python 3.13+ (`uv` 기반 패키지 관리)
- **백엔드:** FastAPI (바이너리 수신 및 파싱 중계)
- **프론트엔드:** Streamlit, Plotly (실시간 시각화)
- **AI/분석:** Scikit-learn (Isolation Forest), Pandas, NumPy
- **데이터 레이크:** PyArrow (Parquet), SQLAlchemy (SQLite)
- **성능/진단:** `pytest-benchmark`, `line_profiler`, `memory_profiler`

## 📋 완료된 마일스톤 (Progress)

### ✅ Milestone 0.1.0 ~ 0.3.0: 기초 인프라
- 가전별 바이너리 프로토콜 정의 및 고성능 파서(`struct.Struct`) 구현.
- 가상 가전 데이터를 생성하는 에뮬레이터 및 제너레이터 구축.
- FastAPI를 활용한 AI HUB 인터페이스 구축.

### ✅ Milestone 0.4.0: 실시간 모니터링
- Streamlit 기반의 대시보드 구축.
- **Push/Pull 분리 아키텍처**: 에뮬레이터(Push) -> API(Storage) -> 대시보드(Polling) 구조 확립.

### ✅ Milestone 0.5.0: 지능형 진단
- **Isolation Forest** 알고리즘 기반 이상 탐지 엔진 구현.
- 이상 점수(Anomaly Score) 및 실제 데이터를 결합한 통합 차트 제공.

### ✅ Milestone 1.0.0: 성능 최적화
- `struct.Struct` 미리 컴파일 기법 적용 (초당 33만 패킷 처리 가능).
- 라인 단위 프로파일링 가이드(`DOCS/PERFORMANCE_PROFILING.md`) 작성.

### ✅ Milestone 1.1.0: 메달리온 아키텍처
- **Bronze(Raw)**: `.bin` 바이너리 원본 보관.
- **Silver(Parsed)**: **Parquet** 포맷의 컬럼 지향 저장소 구축.
- **Gold(Analytical)**: **SQLite**를 통한 분석용 데이터베이스 적재.

## 🤝 협업 및 기록 규칙 (Must Know)

### 1. 작업 방식
- **브랜치 전략**: 마일스톤 기반 브랜치 생성 (예: `1.2.0/Feature-Name`).
- **커밋 메시지**: 한글 위주로 작성하며, `feat`, `fix`, `perf`, `chore` 등의 접두사 사용. 작업마가 가급적 자주 커밋 메지지를 상세하게 기록 합니다.
- **성능 측정 시 주의**: `kernprof` 측정 시 사용한 `@profile` 데코레이터는 **측정 완료 후 반드시 제거**해야 함.

### 2. 문서 체계
- `DOCS/MILESTONE_{N}.md`: 각 단계의 목표와 결과 요약.
- `DOCS/PROTOCOLS.md`: 바이너리 레이아웃 정의서.
- `DOCS/MEDALLION_ARCHITECTURE.md`: 데이터 레이크 구축 및 검증 가이드.
- `DOCS/PERFORMANCE_PROFILING.md`: 성능 및 메모리 진단 가이드.

---
*참고: 이 프로젝트는 단순한 코딩을 넘어 데이터의 흐름과 효율을 연구하는 학습용 지식 베이스입니다.*
