# 가전제품 바이너리 프로토콜 규격 (Protocols)

이 문서는 AI HUB와 FastAPI 간에 송수신되는 가전 데이터의 바이너리 구조를 정의합니다.  
모든 데이터는 **Little Endian (`<`)** 방식으로 처리합니다.

---

## 🏗️ 공통 헤더 (Common Header)
| 필드명 | 타입 | 크기 (Byte) | 설명 |
| :--- | :--- | :--- | :--- |
| Magic Number | `char[2]` | 2 | 프로토콜 식별자 (`BP` - Binary Pong) |
| Device Type | `uint8` | 1 | 0x01: 냉장고, 0x02: 세탁기, 0x03: 에어컨 |
| Payload Length| `uint8` | 1 | 헤더를 제외한 페이로드의 총 길이 |

---

## ❄️ 1. 냉장고 (Refrigerator, 0x01)
- **페이로드 길이:** 4 Bytes

| 필드명 | 타입 | 크기 (Byte) | 설명 |
| :--- | :--- | :--- | :--- |
| Fridge Temp | `int8` | 1 | 냉장실 온도 (-20 ~ 10) |
| Freezer Temp| `int8` | 1 | 냉동실 온도 (-30 ~ -15) |
| Door Open | `uint8` | 1 | 0: 닫힘, 1: 열림 |
| Status Bit | `uint8` | 1 | bit 0: 전원, bit 1: 제빙기 동작, bit 2: 절전 모드 |

---

## 🧺 2. 세탁기 (Washer, 0x02)
- **페이로드 길이:** 6 Bytes

| 필드명 | 타입 | 크기 (Byte) | 설명 |
| :--- | :--- | :--- | :--- |
| Course ID | `uint8` | 1 | 0: 표준, 1: 급속, 2: 울, 3: 이불 |
| Water Level | `uint8` | 1 | 1 ~ 10 레벨 |
| Water Temp | `uint8` | 1 | 20, 30, 40, 60, 95 (단위: ℃) |
| Spin Speed | `uint16` | 2 | RPM (0 ~ 1400) |
| Status Bit | `uint8` | 1 | bit 0: 전원, bit 1: 동작 중, bit 2: 도어 잠금 |

---

## 🌬️ 3. 에어컨 (Air Conditioner, 0x03)
- **페이로드 길이:** 5 Bytes

| 필드명 | 타입 | 크기 (Byte) | 설명 |
| :--- | :--- | :--- | :--- |
| Set Temp | `uint8` | 1 | 설정 온도 (18 ~ 30) |
| Current Temp| `uint8` | 1 | 현재 실내 온도 (15 ~ 40) |
| Mode | `uint8` | 1 | 0: 냉방, 1: 제습, 2: 송풍, 3: 난방 |
| Fan Speed | `uint8` | 1 | 1: 약, 2: 중, 3: 강, 4: 자동 |
| Status Bit | `uint8` | 1 | bit 0: 전원, bit 1: 절전 모드, bit 2: 상하 스윙 |

---

## 🛠️ 비트 연산 (Status Bit) 가이드
각 장치의 마지막 `Status Bit`는 1바이트 내부의 비트별 의미를 가집니다. 파이썬의 `&` (AND), `|` (OR) 연산자를 사용하여 추출합니다.

예시 (냉장고):
- `0x03` (0000 0011) -> 전원 ON (bit 0), 제빙기 동작 ON (bit 1)
