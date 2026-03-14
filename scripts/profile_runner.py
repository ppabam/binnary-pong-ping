import sys
import os

# src 디렉토리를 PYTHONPATH에 추가
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from binnary_pong_ping.parser.refrigerator import RefrigeratorParser
from binnary_pong_ping.parser.base import BaseParser

# 테스트 데이터
REFRIGERATOR_DATA = b'BP\x01\x04\x04\xf1\x00\x03'

def run_profile():
    """
    파서 성능을 라인 단위로 측정하기 위한 진입점 함수.
    이 함수와 내부 호출 함수들을 kernprof가 추적합니다.
    """
    print("🚀 성능 프로파일링 시작 (10,000회 반복)...")
    for _ in range(10000):
        # 1. 헤더 파싱
        header, payload = BaseParser.parse_header(REFRIGERATOR_DATA)
        # 2. 전체 데이터 파싱
        RefrigeratorParser.parse(REFRIGERATOR_DATA)

if __name__ == "__main__":
    # kernprof는 이 파일 내부의 함수 중 @profile 데코레이터가 있거나
    # 명령줄 인자로 지정된 함수를 추적합니다.
    # 스크립트 실행 시 --line-profile 옵션과 함께 사용하세요.
    run_profile()
