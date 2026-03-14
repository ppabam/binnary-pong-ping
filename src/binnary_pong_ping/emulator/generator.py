import random
import time
from typing import Generator
from .refrigerator import RefrigeratorEmulator, RefrigeratorState
from .washer import WasherEmulator, WasherState
from .air_conditioner import AirConditionerEmulator, AirConditionerState

class DeviceDataGenerator:
    """
    가전제품의 실시간 바이너리 데이터를 생성하는 제너레이터 클래스.
    """

    @staticmethod
    def refrigerator_stream(interval: float = 1.0) -> Generator[bytes, None, None]:
        """냉장고 데이터를 생성하는 제너레이터"""
        state = RefrigeratorState(
            fridge_temp=4, freezer_temp=-18, door_open=False,
            is_power_on=True, is_ice_maker_on=True, is_eco_mode_on=False
        )
        while True:
            # 상태 변화 시뮬레이션 (온도 미세 변화)
            state.fridge_temp += random.choice([-1, 0, 1])
            state.fridge_temp = max(-5, min(10, state.fridge_temp))
            
            # 5% 확률로 문 열림 이벤트
            if random.random() < 0.05:
                state.door_open = not state.door_open

            yield RefrigeratorEmulator.pack(state)
            time.sleep(interval)

    @staticmethod
    def washer_stream(interval: float = 2.0) -> Generator[bytes, None, None]:
        """세탁기 데이터를 생성하는 제너레이터"""
        state = WasherState(
            course_id=0, water_level=5, water_temp=40, spin_speed=0,
            is_power_on=True, is_running=False, is_door_locked=False
        )
        while True:
            # 동작 상태 시뮬레이션
            if not state.is_running:
                if random.random() < 0.2: # 20% 확률로 세탁 시작
                    state.is_running = True
                    state.is_door_locked = True
                    state.spin_speed = 800
            else:
                if random.random() < 0.1: # 10% 확률로 세탁 종료
                    state.is_running = False
                    state.is_door_locked = False
                    state.spin_speed = 0

            yield WasherEmulator.pack(state)
            time.sleep(interval)

    @staticmethod
    def air_conditioner_stream(interval: float = 1.5) -> Generator[bytes, None, None]:
        """에어컨 데이터를 생성하는 제너레이터"""
        state = AirConditionerState(
            set_temp=24, current_temp=26, mode=0, fan_speed=2,
            is_power_on=True, is_eco_mode_on=False, is_swing_on=True
        )
        while True:
            # 현재 온도 변화 시뮬레이션
            if state.is_power_on:
                if state.current_temp > state.set_temp:
                    state.current_temp -= 1
                elif state.current_temp < state.set_temp:
                    state.current_temp += 1
            
            # 가끔 현재 온도가 튀는 이상 현상 시뮬레이션 (노이즈)
            if random.random() < 0.02:
                state.current_temp += 10 # 급격한 온도 상승

            yield AirConditionerEmulator.pack(state)
            time.sleep(interval)
