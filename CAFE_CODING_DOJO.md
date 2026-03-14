# ☕ 5시간 카페 코딩 수련장 (Pythonic Mastery)

이 문서는 `binnary-pong-ping` 프로젝트를 기반으로, **파이썬 내장 객체 및 파이썬스러운(Pythonic) 코딩**을 다다다다 외워서 칠 수 있도록 훈련하기 위한 5시간 분량의 **카페 코딩 커리큘럼**입니다.

---

## 🕒 1교시 (0.0h - 1.0h): Dataclass와 Enum의 우아한 결합
현재 `parser/refrigerator.py`를 보면 비트 마스킹과 데이터 보관을 하드코딩된 상수와 일반 Dataclass로 처리하고 있습니다. 이를 파이썬 표준 라이브러리를 활용해 극적으로 우아하게 만들어 봅니다.

**🔥 수련 목표:** `enum`, `dataclasses`, `__slots__` 타이핑 익히기
1. **IntFlag 도입 (`enum` 모듈)**:
   - `MASK_POWER = (1 << 0)` 같은 상수를 `enum.IntFlag`로 묶어봅시다. 비트 연산을 지원하는 파이썬 내장 열거형입니다.
2. **메모리 최적화 (`slots=True`)**:
   - `RefrigeratorData`에 `@dataclass(slots=True)`를 적용해보세요. 
   - 실시간으로 쏟아지는 수백만 개의 객체를 생성할 때 딕셔너리 할당을 막아 서버 메모리 사용량을 획기적으로 줄일 수 있습니다. (프로파일러로 메모리 차이를 비교해보는 재미가 쏠쏠합니다!)

---

## 🕒 2교시 (1.0h - 2.0h): Itertools와 Generator의 마법
`emulator/generator.py`의 `while True:` 루프는 직관적이지만, 파이썬의 꽃인 `itertools`를 활용하면 더 선언적(Declarative)으로 짤 수 있습니다.

**🔥 수련 목표:** `yield`, `itertools.cycle`, `itertools.accumulate` 근육 키우기
1. **무한 사이클 (`itertools.cycle`)**:
   - 에어컨의 모드(0, 1, 2)가 순차적으로 변하는 로직을 `while`문 내장 카운터 대신 `cycle([0, 1, 2])`로 만들어 `next()`로 뽑아 쓰는 연습을 해보세요.
2. **랜덤 워크 (`itertools.accumulate`)**:
   - 온도가 미세하게 변하는 로직(`state.fridge_temp += random.choice([-1, 0, 1])`)을 `accumulate`와 `random.choices`의 조합 제너레이터로 분리해보세요. 코드가 함수형에 가까워집니다.

---

## 🕒 3교시 (2.0h - 3.0h): Map, Filter 그리고 lambda 다루기
FastAPI나 Streamlit 쪽에서 파싱된 결과를 필터링하거나 묶을 때 리스트 컴프리헨션(List Comprehension)을 자주 씁니다. 하지만 때론 원시적인 `map`과 `filter`가 지연 평가(Lazy Evaluation) 관점에서 더 유리할 수 있습니다.

**🔥 수련 목표:** `map`, `filter`, `any`, `all` 내장 함수 숙달
1. **List Comprehension vs Map/Filter**:
   - 임의의 바이너리 페이로드 더미(10만 개)를 만들고, `[x for x in data if x > 10]` 방식과 `filter(lambda x: x > 10, data)` 방식을 각각 `test_performance.py`의 벤치마크로 비교해보세요.
2. **`any()`와 `all()`**:
   - 세탁기, 에어컨, 냉장고의 `is_power_on` 상태 중 하나라도 꺼져있으면 경고를 보내는 로직 파이프라인을 `any()`를 활용해 단 한 줄로 짜는 연습을 해봅시다.

---

## 🕒 4교시 (3.0h - 4.0h): Functools로 함수의 한계 돌파
파이썬 내장 라이브러리의 숨은 꿀, `functools` 모듈을 프로젝트에 적용해봅시다.

**🔥 수련 목표:** `partial`, `lru_cache`, `reduce` 체화하기
1. **`functools.partial`**:
   - 에뮬레이터에서 각 기기별 제너레이터를 호출할 때, 기본 interval 시간을 `partial`로 미리 고정시켜 팩토리 함수처럼 사용하는 구조로 리팩토링해보세요.
2. **`functools.cached_property`**:
   - 만약 파서 객체 내에서 반복적으로 계산되지만 값이 변하지 않는 메서드가 있다면(예: 특정 온도 변환 로직), `@cached_property`를 달아 연산 비용을 0으로 만드는 연습을 해봅니다.

---

## 🕒 5교시 (4.0h - 5.0h): 파이썬 빌트인만으로 TDD 벤치마킹 마무리
지금까지 수련한 모든 코드가 실제로 더 빠른지? 아니면 멋지기만 한건지? 직접 증명하며 카페 코딩을 마무리합니다.

**🔥 수련 목표:** `timeit`, `cProfile` 빌트인 모듈 손에 익히기
1. **내장 `timeit` 모듈 암기**:
   - 터미널에서 `python -m timeit -s "from parser.refrigerator import RefrigeratorParser" ...` 처럼 터미널 원라이너로 벤치마크를 수행하는 타이핑을 손에 익힙니다. (pytest-benchmark를 켜기 귀찮을 때 최고입니다.)
2. **최종 PR 작성**:
   - `2.0.0/init` 브랜치에 오늘 연습하며 리팩토링한 코드를 커밋하고, 스스로의 TDD 결과 수치를 커밋 메시지에 자랑스럽게 적어보세요!

---
*💡 팁: 코드를 다 지우고 백지 상태에서 위 개념들을 안 보고 (다다다다!) 타이핑이 가능할 때까지 `__main__` 블록 하나 띄워놓고 연습해보는 것이 진정한 "수련"입니다.*
