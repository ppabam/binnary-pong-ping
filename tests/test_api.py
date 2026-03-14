import pytest
from fastapi.testclient import TestClient
from binnary_pong_ping.api.main import app
from binnary_pong_ping.emulator.refrigerator import RefrigeratorEmulator, RefrigeratorState
from binnary_pong_ping.emulator.washer import WasherEmulator, WasherState

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_api_parse_refrigerator():
    # 1. 에뮬레이터로 바이너리 데이터 생성
    state = RefrigeratorState(
        fridge_temp=5, freezer_temp=-20, door_open=False,
        is_power_on=True, is_ice_maker_on=True, is_eco_mode_on=False
    )
    binary_data = RefrigeratorEmulator.pack(state)

    # 2. API 전송 (Content-Type: application/octet-stream)
    response = client.post(
        "/parse-device-data",
        content=binary_data,
        headers={"Content-Type": "application/octet-stream"}
    )

    # 3. 결과 검증
    assert response.status_code == 200
    data = response.json()
    assert data["header"]["device_type"] == 0x01
    assert data["payload"]["fridge_temp"] == 5
    assert data["payload"]["is_power_on"] is True
    assert data["payload"]["is_ice_maker_on"] is True

def test_api_parse_washer():
    # 1. 에뮬레이터로 바이너리 데이터 생성
    state = WasherState(
        course_id=1, water_level=5, water_temp=40, spin_speed=1000,
        is_power_on=True, is_running=True, is_door_locked=True
    )
    binary_data = WasherEmulator.pack(state)

    # 2. API 전송
    response = client.post(
        "/parse-device-data",
        content=binary_data,
        headers={"Content-Type": "application/octet-stream"}
    )

    # 3. 결과 검증
    assert response.status_code == 200
    data = response.json()
    assert data["header"]["device_type"] == 0x02
    assert data["payload"]["spin_speed"] == 1000
    assert data["payload"]["is_door_locked"] is True

def test_api_parse_invalid_data():
    # 잘못된 바이너리 데이터 전송
    response = client.post(
        "/parse-device-data",
        content=b"INVALID_DATA",
        headers={"Content-Type": "application/octet-stream"}
    )
    assert response.status_code == 422 # Validation Error (ValueError)
