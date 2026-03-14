import struct
from dataclasses import dataclass
from .base import BaseEmulator

@dataclass
class RefrigeratorState:
    fridge_temp: int
    freezer_temp: int
    door_open: bool
    is_power_on: bool
    is_ice_maker_on: bool
    is_eco_mode_on: bool

class RefrigeratorEmulator(BaseEmulator):
    DEVICE_TYPE = 0x01
    PAYLOAD_FORMAT = "<bbBB"  # Little Endian, int8, int8, uint8, uint8
    PAYLOAD_LENGTH = struct.calcsize(PAYLOAD_FORMAT)

    @classmethod
    def pack(cls, state: RefrigeratorState) -> bytes:
        """
        냉장고 상태 객체를 바이너리 데이터로 패킹합니다.
        """
        # 상태 비트 구성
        status_bit = 0
        if state.is_power_on: status_bit |= (1 << 0)
        if state.is_ice_maker_on: status_bit |= (1 << 1)
        if state.is_eco_mode_on: status_bit |= (1 << 2)

        payload = struct.pack(
            cls.PAYLOAD_FORMAT,
            state.fridge_temp,
            state.freezer_temp,
            int(state.door_open),
            status_bit
        )

        header = cls.pack_header(cls.DEVICE_TYPE, cls.PAYLOAD_LENGTH)
        return header + payload
