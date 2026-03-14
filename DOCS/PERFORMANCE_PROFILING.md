# ⏱️ 성능 및 메모리 프로파일링 가이드 (최종본)

이 문서는 `binnary-pong-ping` 프로젝트의 성능(CPU)과 메모리 사용량을 측정하고 분석하는 모든 방법을 설명합니다.

---

## ⚠️ 0. 중요: `@profile` 데코레이터 사용 규칙

`line_profiler`를 사용하여 라인 단위 측정을 할 때는 소스 코드에 `@profile`을 추가해야 합니다.
1.  **추가**: 측정하고 싶은 함수 바로 위에 `@profile`을 작성합니다.
2.  **측정**: `kernprof` 명령어를 실행합니다.
3.  **제거**: 측정이 끝나면 **반드시 `@profile`을 삭제**하세요. (삭제하지 않으면 일반 실행 시 `NameError`가 발생하여 프로그램이 멈춥니다.)

---

## 🔍 1. 파이참(PyCharm) 등 IDE에서 시각적으로 측정하기

터미널 명령어가 복잡하다면 IDE의 내장 도구를 활용하는 것이 가장 편리합니다.

### ✅ PyCharm (Professional Edition)
1.  **Profile 실행**: 상단 실행 버튼 옆의 `...` (삼점 메뉴) 또는 `Run` 메뉴에서 **'Profile <파일명>'**을 선택합니다.
2.  **Call Graph**: 함수 간의 호출 관계와 소요 시간을 시각적으로 보여줍니다. (가장 붉은색 노드가 병목 지점입니다.)
3.  **Statistics**: 각 함수별 실행 횟수와 총 시간을 표 형태로 보여줍니다.

### ✅ VS Code
1.  `Python Test Explorer`를 통해 테스트를 실행하거나, `Python: Profile` 확장을 설치하여 측정할 수 있습니다.
2.  기본적으로 파이썬 표준 라이브러리인 `cProfile` 결과를 시각화해 줍니다.

---

## 🧠 2. 메모리 사용량 측정 (Memory Profiling)

메모리 누수(Memory Leak)가 의심되거나 데이터 처리 중 메모리 점유율이 궁금할 때 사용합니다.

### 🛠️ 도구: `memory_profiler`
1.  **설치**: `uv add memory-profiler`
2.  **사용법**: CPU 프로파일링과 동일하게 함수 위에 `@profile`을 붙입니다.
3.  **실행**:
    ```bash
    uv run python -m memory_profiler scripts/profile_runner.py
    ```

### 📊 결과 해석
| Line # | Mem usage | Increment | Line Contents |
| :--- | :--- | :--- | :--- |
| 24 | 45.2 MiB | 0.0 MiB | `def parse(cls, data):` |
| 25 | 45.8 MiB | 0.6 MiB | `result = RefrigeratorData(...)` |

- **Increment**: 해당 라인이 실행되면서 추가로 사용한 메모리 양입니다. 객체를 대량으로 생성할 때 이 수치가 올라갑니다.

---

## 📂 3. `.lprof` 바이너리 파일 분석

`kernprof`가 생성한 `.lprof` 파일은 나중에 분석가에게 전달하거나 기록용으로 보관할 수 있습니다.

- **텍스트로 변환하여 보기**:
    ```bash
    uv run python -m line_profiler <생성된파일명>.lprof
    ```
- **팁**: `.lprof` 파일은 바이너리 형태이므로 메모장으로 열면 깨져 보입니다. 반드시 위 명령어를 사용하세요.

---

## 📈 4. 최종 결과 해석 가이드 (우리 프로젝트 기준)

우리 파싱 엔진의 프로파일링 결과, **순수 연산(Bitwise, Struct)보다 객체 생성(Dataclass)**에 더 많은 시간이 소요됨을 확인했습니다.
- 만약 **극도의 성능**이 필요하다면: `dataclass` 대신 `namedtuple`이나 `dict`를 사용하는 것이 더 빠를 수 있습니다.
- 하지만 **유지보수와 가독성**을 위해: 현재의 `dataclass` 구조를 유지하되, `struct.Struct` 미리 컴파일 기법을 적용하여 파싱 자체의 오버헤드를 최소화했습니다.

---
*이 가이드를 활용하여 프로젝트의 안정성과 성능을 지속적으로 모니터링하세요!*
