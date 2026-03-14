# Milestone 0.3.0: FastAPI 백엔드 통합 (AI HUB Interface)

## 🎯 작업 목표
- AI HUB 역할을 수행하는 장치들로부터 바이너리 데이터를 수신하는 FastAPI 서버 구축
- 수신된 데이터의 헤더를 분석하여 적절한 파서(냉장고, 세탁기, 에어컨)로 데이터 라우팅
- 파싱된 결과를 JSON 형태로 반환하여 대시보드 및 분석 엔진에서 사용할 수 있게 함

## 📅 진행 상황
- [x] 마일스톤 계획 수립 및 브랜치 생성 (`0.3.0/FastAPI-Integration`)
- [x] FastAPI 및 의존성 설치 (`fastapi[standard]`)
- [x] FastAPI 기본 앱 및 엔드포인트 구현 (`src/binnary_pong_ping/api/main.py`)
- [x] 바이너리 데이터 수신 및 파싱 로직 연동
- [x] API 단위 테스트 및 통합 테스트 작성 (`tests/test_api.py`)

## 💡 주요 개념 정리 (학습)
### 1. FastAPI와 바이너리 데이터 수신
- HTTP Request의 Body를 `bytes` 타입으로 직접 수신하여 `struct` 모듈로 전달할 수 있습니다.
- `Content-Type: application/octet-stream`을 사용하여 명시적으로 바이너리 데이터를 주고받는 것이 정석입니다.

### 2. 의존성 주입 (Dependency Injection)
- 공통 파싱 로직이나 설정값을 엔드포인트에 주입하여 코드 재사용성과 테스트 용이성을 높입니다.

---
*진행 상황에 따라 실시간으로 업데이트됩니다.*
