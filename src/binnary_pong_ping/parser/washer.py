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
    PAYLOAD_FORMAT = "<BBBHB"  # Little Endian, uint8, uint8, uint8, uint16, uint8
    PAYLOAD_SIZE = struct.calcsize(PAYLOAD_FORMAT)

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

        course_id, water_level, water_temp, spin_speed, status_bit = struct.unpack(
            cls.PAYLOAD_FORMAT, payload[:cls.PAYLOAD_SIZE]
        )

        # 비트 연산으로 상태값 추출
        is_power_on = bool(status_bit & (1 << 0))
        is_running = bool(status_bit & (1 << 1))
        is_door_locked = bool(status_bit & (1 << 2))

        return WasherData(
            course_id=course_id,
            water_level=water_level,
            water_temp=water_temp,
            spin_speed=spin_speed,
            is_power_on=is_power_on,
            is_running=is_running,
            is_door_locked=is_door_locked
        )
