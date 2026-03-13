import pytest
from binnary_pong_ping.parser.washer import WasherParser, WasherData
from binnary_pong_ping.parser.air_conditioner import AirConditionerParser, AirConditionerData

def test_washer_parser_success():
    """
    세탁기 바이너리 데이터 파싱 테스트.
    Payload: Course(1:급속), WaterLevel(5), WaterTemp(40), Spin(800:0x0320), Status(5:Power+DoorLock)
    """
    # Header: BP, Type:0x02, Len:6
    # Payload: 0x01, 0x05, 0x28, 0x20, 0x03, 0x05 (Spin is Little Endian)
    raw_data = b'BP\x02\x06\x01\x05\x28\x20\x03\x05'
    
    result = WasherParser.parse(raw_data)
    
    assert result.course_id == 1
    assert result.water_level == 5
    assert result.water_temp == 40
    assert result.spin_speed == 800
    assert result.is_power_on is True
    assert result.is_running is False
    assert result.is_door_locked is True

def test_air_conditioner_parser_success():
    """
    에어컨 바이너리 데이터 파싱 테스트.
    Payload: Set(24), Current(26), Mode(0:냉방), Fan(2:중), Status(1:Power)
    """
    # Header: BP, Type:0x03, Len:5
    # Payload: 0x18, 0x1a, 0x00, 0x02, 0x01
    raw_data = b'BP\x03\x05\x18\x1a\x00\x02\x01'
    
    result = AirConditionerParser.parse(raw_data)
    
    assert result.set_temp == 24
    assert result.current_temp == 26
    assert result.mode == 0
    assert result.fan_speed == 2
    assert result.is_power_on is True
    assert result.is_eco_mode_on is False
    assert result.is_swing_on is False
