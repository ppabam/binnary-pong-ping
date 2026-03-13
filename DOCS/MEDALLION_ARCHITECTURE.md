# 🏅 메달리온 아키텍처 (Medallion Architecture) 실무 가이드

이 프로젝트는 데이터의 신뢰성과 분석 효율성을 극대화하기 위해 데이터를 3단계 계층(Bronze, Silver, Gold)으로 정제하여 저장합니다.

---

## 🏗️ 1. 레이어별 상세 구현 및 저장 방식

### 🥉 Bronze Layer (Raw Data Storage)
- **저장 방식**: 원시 바이너리(Binary) 데이터 그대로 파일 저장.
- **포맷**: `{device_type}_{timestamp}.bin`
- **위치**: `data/bronze/`
- **의미**: "원본 보존의 원칙". 파싱 로직에 버그가 발견되거나 요구사항이 변경되어도 이 원본 데이터만 있으면 언제든 과거 데이터를 다시 파싱할 수 있습니다.

### 🥈 Silver Layer (Cleaned Columnar Storage)
- **저장 방식**: 파싱된 데이터를 Pandas DataFrame으로 변환 후 누적 저장.
- **포맷**: **Apache Parquet** (`.parquet`)
    - **압축**: Snappy 압축 엔진 사용 (공간 절약)
    - **컬럼 기반**: 특정 가전의 특정 필드(예: 냉장실 온도)만 대량으로 집계할 때 행 전체를 읽지 않아도 되어 속도가 매우 빠릅니다.
- **위치**: `data/silver/devices.parquet`

### 🥇 Gold Layer (Analytical Database)
- **저장 방식**: 최종 진단 결과와 핵심 상태값을 관계형 DB에 삽입.
- **포맷**: **SQLite (RDBMS)**
- **위치**: `data/gold/pong_ping.db`
- **의미**: 복잡한 SQL 쿼리(JOIN, Group By)를 통해 장치별 이상 징후 통계, 시간대별 고장 빈도 등을 실시간으로 추출하기 위해 사용합니다.

---

## 🔄 2. 데이터 파이프라인 흐름 (FastAPI)

1.  **Ingest**: 에뮬레이터로부터 `bytes` 데이터 수신.
2.  **Bronze**: 수신 즉시 파일 시스템에 `.bin`으로 기록.
3.  **Parse & Clean**: `BaseParser`를 통해 정제된 Dictionary 객체 생성.
4.  **Silver**: 기존 Parquet 파일을 로드하여 새 데이터를 합친 후 다시 저장.
5.  **Gold**: SQLAlchemy ORM을 사용하여 SQLite DB에 `DeviceHistory` 레코드 삽입.

---

## 🚀 3. 테스트 및 데이터 검증 방법 (Verification)

데이터가 각 레이어에 잘 쌓이고 있는지 아래 명령어로 확인해 보세요.

### 1) Bronze 데이터 확인
```bash
ls -lh data/bronze/
# 생성된 .bin 파일들의 목록과 크기를 확인합니다.
```

### 2) Silver (Parquet) 데이터 조회 (Python)
터미널에서 아래 코드를 실행하여 정제된 데이터를 읽어보세요.
```python
import pandas as pd
df = pd.read_parquet('data/silver/devices.parquet')
print(df.tail()) # 최신 데이터 5건 확인
print(df.info()) # 컬럼 타입 및 압축 정보 확인
```

### 3) Gold (DB) 데이터 조회 (SQL)
SQLite CLI 또는 DB 브라우저를 사용하여 쿼리를 날려보세요.
```bash
# sqlite3 도구가 설치된 경우
sqlite3 data/gold/pong_ping.db "SELECT * FROM device_history ORDER BY id DESC LIMIT 5;"
```

---
*메달리온 아키텍처는 단순한 저장을 넘어, 데이터의 '계보(Lineage)'를 관리하는 현대적인 데이터 엔지니어링의 정수입니다.*
