import pytest
from binnary_pong_ping.parser.refrigerator import RefrigeratorParser, RefrigeratorData

def test_refrigerator_parser_success():
    """
    정상적인 냉장고 바이너리 데이터를 파싱하는 테스트.
    Magic: 'BP'
    Type: 0x01 (Refrigerator)
    Length: 4 (Payload size)
    Payload:
      - Fridge Temp: 4 (0x04)
      - Freezer Temp: -15 (0xF1) -> 2's complement for int8
      - Door Open: 0 (False)
      - Status Bit: 3 (0x03) -> Power On(1), Ice Maker On(2)
    """
    # 0x42 0x50 0x01 0x04 | 0x04 0xf1 0x00 0x03
    raw_data = b'BP\x01\x04\x04\xf1\x00\x03'
    
    result = RefrigeratorParser.parse(raw_data)
    
    assert isinstance(result, RefrigeratorData)
    assert result.fridge_temp == 4
    assert result.freezer_temp == -15
    assert result.door_open is False
    assert result.is_power_on is True
    assert result.is_ice_maker_on is True
    assert result.is_eco_mode_on is False

def test_refrigerator_parser_invalid_magic():
    """잘못된 Magic Number가 들어왔을 때 예외가 발생하는지 테스트."""
    raw_data = b'XX\x01\x04\x04\xf1\x00\x03'
    with pytest.raises(ValueError, match="유효하지 않은 Magic Number"):
        RefrigeratorParser.parse(raw_data)

def test_refrigerator_parser_wrong_device():
    """다른 장치(세탁기: 0x02) 데이터가 들어왔을 때 예외가 발생하는지 테스트."""
    raw_data = b'BP\x02\x04\x04\xf1\x00\x03'
    with pytest.raises(ValueError, match="냉장고 장치 타입이 아닙니다"):
        RefrigeratorParser.parse(raw_data)
