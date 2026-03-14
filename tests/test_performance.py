import pytest
import struct
from binnary_pong_ping.parser.refrigerator import RefrigeratorParser
from binnary_pong_ping.parser.washer import WasherParser
from binnary_pong_ping.parser.air_conditioner import AirConditionerParser

# 테스트용 대량 데이터 생성 (성능 측정을 위해 10,000번 반복 파싱)
ITERATIONS = 10000
REFRIGERATOR_DATA = b'BP\x01\x04\x04\xf1\x00\x03'
WASHER_DATA = b'BP\x02\x06\x01\x05\x28\x20\x03\x05'
AC_DATA = b'BP\x03\x05\x18\x1a\x00\x02\x01'

@pytest.mark.line_profile
def test_refrigerator_parser_line_profile():
    """냉장고 파서 라인 프로파일링"""
    for _ in range(ITERATIONS):
        RefrigeratorParser.parse(REFRIGERATOR_DATA)

@pytest.mark.line_profile
def test_washer_parser_line_profile():
    """세탁기 파서 라인 프로파일링"""
    for _ in range(ITERATIONS):
        WasherParser.parse(WASHER_DATA)

def test_refrigerator_benchmark(benchmark):
    """냉장고 파서 벤치마크 측정"""
    benchmark(RefrigeratorParser.parse, REFRIGERATOR_DATA)

def test_washer_benchmark(benchmark):
    """세탁기 파서 벤치마크 측정"""
    benchmark(WasherParser.parse, WASHER_DATA)
