import pytest
from binnary_pong_ping.emulator.refrigerator import RefrigeratorEmulator, RefrigeratorState
from binnary_pong_ping.parser.refrigerator import RefrigeratorParser
from binnary_pong_ping.emulator.washer import WasherEmulator, WasherState
from binnary_pong_ping.parser.washer import WasherParser
from binnary_pong_ping.emulator.air_conditioner import AirConditionerEmulator, AirConditionerState
from binnary_pong_ping.parser.air_conditioner import AirConditionerParser

def test_refrigerator_roundtrip():
    original_state = RefrigeratorState(
        fridge_temp=3, freezer_temp=-18, door_open=True,
        is_power_on=True, is_ice_maker_on=False, is_eco_mode_on=True
    )
    
    # Pack
    packed_data = RefrigeratorEmulator.pack(original_state)
    
    # Parse
    parsed_data = RefrigeratorParser.parse(packed_data)
    
    assert parsed_data.fridge_temp == original_state.fridge_temp
    assert parsed_data.freezer_temp == original_state.freezer_temp
    assert parsed_data.door_open == original_state.door_open
    assert parsed_data.is_power_on == original_state.is_power_on
    assert parsed_data.is_ice_maker_on == original_state.is_ice_maker_on
    assert parsed_data.is_eco_mode_on == original_state.is_eco_mode_on

def test_washer_roundtrip():
    original_state = WasherState(
        course_id=2, water_level=7, water_temp=60, spin_speed=1200,
        is_power_on=True, is_running=True, is_door_locked=True
    )
    
    packed_data = WasherEmulator.pack(original_state)
    parsed_data = WasherParser.parse(packed_data)
    
    assert parsed_data.course_id == original_state.course_id
    assert parsed_data.water_level == original_state.water_level
    assert parsed_data.water_temp == original_state.water_temp
    assert parsed_data.spin_speed == original_state.spin_speed
    assert parsed_data.is_power_on == original_state.is_power_on
    assert parsed_data.is_running == original_state.is_running
    assert parsed_data.is_door_locked == original_state.is_door_locked

def test_air_conditioner_roundtrip():
    original_state = AirConditionerState(
        set_temp=22, current_temp=25, mode=1, fan_speed=3,
        is_power_on=True, is_eco_mode_on=True, is_swing_on=False
    )
    
    packed_data = AirConditionerEmulator.pack(original_state)
    parsed_data = AirConditionerParser.parse(packed_data)
    
    assert parsed_data.set_temp == original_state.set_temp
    assert parsed_data.current_temp == original_state.current_temp
    assert parsed_data.mode == original_state.mode
    assert parsed_data.fan_speed == original_state.fan_speed
    assert parsed_data.is_power_on == original_state.is_power_on
    assert parsed_data.is_eco_mode_on == original_state.is_eco_mode_on
    assert parsed_data.is_swing_on == original_state.is_swing_on
