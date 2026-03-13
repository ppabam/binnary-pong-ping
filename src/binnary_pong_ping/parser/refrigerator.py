import struct
from dataclasses import dataclass
from .base import BaseParser

@dataclass
class RefrigeratorData:
    fridge_temp: int
    freezer_temp: int
    door_open: bool
    is_power_on: bool
    is_ice_maker_on: bool
    is_eco_mode_on: bool

class RefrigeratorParser(BaseParser):
    # 최적화: struct 객체를 미리 컴파일하여 반복 파싱 속도 향상
    PAYLOAD_STRUCT = struct.Struct("<bbBB")
    PAYLOAD_SIZE = PAYLOAD_STRUCT.size

    # 비트 마스크 상수 정의
    MASK_POWER = (1 << 0)
    MASK_ICE_MAKER = (1 << 1)
    MASK_ECO_MODE = (1 << 2)

    @classmethod
    def parse(cls, data: bytes) -> RefrigeratorData:
        """
        냉장고 바이너리 데이터를 파싱합니다.
        """
        header, payload = cls.parse_header(data)

        if header.device_type != 0x01:
            raise ValueError(f"냉장고 장치 타입이 아닙니다 (0x01 != {hex(header.device_type)})")

        if len(payload) < cls.PAYLOAD_SIZE:
             raise ValueError(f"냉장고 페이로드 길이가 너무 짧습니다 (필요: {cls.PAYLOAD_SIZE})")

        # 최적화: 미리 컴파일된 객체로 unpack 수행
        fridge_temp, freezer_temp, door_open, status_bit = cls.PAYLOAD_STRUCT.unpack(payload[:cls.PAYLOAD_SIZE])

        return RefrigeratorData(
            fridge_temp=fridge_temp,
            freezer_temp=freezer_temp,
            door_open=bool(door_open),
            is_power_on=bool(status_bit & cls.MASK_POWER),
            is_ice_maker_on=bool(status_bit & cls.MASK_ICE_MAKER),
            is_eco_mode_on=bool(status_bit & cls.MASK_ECO_MODE)
        )
