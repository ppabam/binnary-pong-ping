import struct
from dataclasses import dataclass
from .base import BaseParser

@dataclass
class WasherData:
    course_id: int
    water_level: int
    water_temp: int
    spin_speed: int
    is_power_on: bool
    is_running: bool
    is_door_locked: bool

class WasherParser(BaseParser):
    # 최적화: struct 객체를 미리 컴파일하여 반복 파싱 속도 향상
    PAYLOAD_STRUCT = struct.Struct("<BBBHB")
    PAYLOAD_SIZE = PAYLOAD_STRUCT.size

    # 비트 마스크 상수 정의
    MASK_POWER = (1 << 0)
    MASK_RUNNING = (1 << 1)
    MASK_DOOR_LOCKED = (1 << 2)

    @classmethod
    def parse(cls, data: bytes) -> WasherData:
        """
        세탁기 바이너리 데이터를 파싱합니다.
        """
        header, payload = cls.parse_header(data)

        if header.device_type != 0x02:
            raise ValueError(f"세탁기 장치 타입이 아닙니다 (0x02 != {hex(header.device_type)})")

        if len(payload) < cls.PAYLOAD_SIZE:
             raise ValueError(f"세탁기 페이로드 길이가 너무 짧습니다 (필요: {cls.PAYLOAD_SIZE})")

        course_id, water_level, water_temp, spin_speed, status_bit = cls.PAYLOAD_STRUCT.unpack(payload[:cls.PAYLOAD_SIZE])

        return WasherData(
            course_id=course_id,
            water_level=water_level,
            water_temp=water_temp,
            spin_speed=spin_speed,
            is_power_on=bool(status_bit & cls.MASK_POWER),
            is_running=bool(status_bit & cls.MASK_RUNNING),
            is_door_locked=bool(status_bit & cls.MASK_DOOR_LOCKED)
        )
