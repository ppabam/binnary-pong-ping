# Milestone 1.1.0: 메달리온 아키텍처 (Medallion Architecture)

## 🎯 작업 목표
- 데이터 엔지니어링 표준인 메달리온 아키텍처(Bronze/Silver/Gold)를 파이프라인에 적용
- **Bronze**: 바이너리 원본 데이터 보관 (`.bin`)
- **Silver**: 정제된 파싱 데이터를 컬럼 지향 저장소인 **Parquet**으로 변환 및 저장
- **Gold**: 최종 분석 결과를 관계형 데이터베이스(**SQLite**)에 적재하여 실시간 쿼리 및 대시보드 대응

## 📅 진행 상황
- [x] 마일스톤 계획 수립 및 브랜치 생성 (`1.1.0/Medallion-Architecture`)
- [ ] 데이터 레이어별 저장소 구축 (`src/binnary_pong_ping/storage/`)
- [ ] Pandas/PyArrow 기반의 Silver 레이어(Parquet) 저장 로직 구현
- [ ] SQLAlchemy 기반의 Gold 레이어(DB) 적재 로직 구현
- [ ] FastAPI 엔드포인트에 메달리온 파이프라인 연동

## 💡 주요 개념 정리 (학습)
### 1. 메달리온 아키텍처
- 데이터를 단계별로 정제하여 신뢰성과 분석 성능을 모두 확보하는 아키텍처입니다.

### 2. Parquet (Columnar Storage)
- 분석을 위한 데이터 저장에 특화된 포맷입니다. 압축률이 뛰어나고 필요한 컬럼만 읽어올 수 있어 속도가 매우 빠릅니다.

---
*진행 상황에 따라 실시간으로 업데이트됩니다.*
