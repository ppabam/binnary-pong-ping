# Agent Instructions (AI Assistant Guide)

이 파일은 AI 코딩 어시스턴트(Cursor, Windsurf, GitHub Copilot 등)가 `binnary-pong-ping` 프로젝트에서 작업할 때 우선적으로 참고해야 할 지침을 담고 있습니다.

## 핵심 규칙 (Core Rules)

가장 중요한 프로젝트 헌장과 협업 가이드는 **[GEMINI.md](./GEMINI.md)** 파일에 존재합니다. 어떠한 코드 변경이나 아키텍처 결정을 내리기 전에 **반드시 `GEMINI.md`를 읽고 숙지**하세요.

1. **기술 스택 준수**: 
   - Python 3.13+ (`uv` 기반)
   - FastAPI, Streamlit, PyArrow(Parquet), SQLite를 주로 사용
2. **코드 최적화**: 바이너리 파싱 시 `struct.Struct` 등을 사용하여 성능 최적화 진행.
3. **브랜치 작성 규칙**: 마일스톤 기반 브랜치 생성 (예: `2.0.0/Feature-Name`)
4. **커밋 규칙**: 한글 위주 작성 및 `feat`, `fix`, `perf`, `chore` 등의 Prefix 사용

추가적인 문서는 `DOCS/` 디렉토리를 참고하세요.
