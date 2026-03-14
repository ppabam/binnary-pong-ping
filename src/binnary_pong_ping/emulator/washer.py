import struct
from dataclasses import dataclass
from .base import BaseEmulator

@dataclass
class WasherState:
    course_id: int
    water_level: int
    water_temp: int
    spin_speed: int
    is_power_on: bool
    is_running: bool
    is_door_locked: bool

class WasherEmulator(BaseEmulator):
    DEVICE_TYPE = 0x02
    PAYLOAD_FORMAT = "<BBBHB"  # Little Endian, uint8, uint8, uint8, uint16, uint8
    PAYLOAD_LENGTH = struct.calcsize(PAYLOAD_FORMAT)

    @classmethod
    def pack(cls, state: WasherState) -> bytes:
        """
        세탁기 상태 객체를 바이너리 데이터로 패킹합니다.
        """
        # 상태 비트 구성
        status_bit = 0
        if state.is_power_on: status_bit |= (1 << 0)
        if state.is_running: status_bit |= (1 << 1)
        if state.is_door_locked: status_bit |= (1 << 2)

        payload = struct.pack(
            cls.PAYLOAD_FORMAT,
            state.course_id,
            state.water_level,
            state.water_temp,
            state.spin_speed,
            status_bit
        )

        header = cls.pack_header(cls.DEVICE_TYPE, cls.PAYLOAD_LENGTH)
        return header + payload
