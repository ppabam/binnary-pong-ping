import struct
from dataclasses import dataclass
from .base import BaseEmulator

@dataclass
class AirConditionerState:
    set_temp: int
    current_temp: int
    mode: int
    fan_speed: int
    is_power_on: bool
    is_eco_mode_on: bool
    is_swing_on: bool

class AirConditionerEmulator(BaseEmulator):
    DEVICE_TYPE = 0x03
    PAYLOAD_FORMAT = "<BBBBB"  # Little Endian, 5x uint8
    PAYLOAD_LENGTH = struct.calcsize(PAYLOAD_FORMAT)

    @classmethod
    def pack(cls, state: AirConditionerState) -> bytes:
        """
        에어컨 상태 객체를 바이너리 데이터로 패킹합니다.
        """
        # 상태 비트 구성
        status_bit = 0
        if state.is_power_on: status_bit |= (1 << 0)
        if state.is_eco_mode_on: status_bit |= (1 << 1)
        if state.is_swing_on: status_bit |= (1 << 2)

        payload = struct.pack(
            cls.PAYLOAD_FORMAT,
            state.set_temp,
            state.current_temp,
            state.mode,
            state.fan_speed,
            status_bit
        )

        header = cls.pack_header(cls.DEVICE_TYPE, cls.PAYLOAD_LENGTH)
        return header + payload
