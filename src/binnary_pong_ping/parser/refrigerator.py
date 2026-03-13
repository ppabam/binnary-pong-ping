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
    PAYLOAD_FORMAT = "<bbBB"  # Little Endian, int8, int8, uint8, uint8
    PAYLOAD_SIZE = struct.calcsize(PAYLOAD_FORMAT)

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

        fridge_temp, freezer_temp, door_open, status_bit = struct.unpack(cls.PAYLOAD_FORMAT, payload[:cls.PAYLOAD_SIZE])

        # 비트 연산으로 상태값 추출
        is_power_on = bool(status_bit & (1 << 0))
        is_ice_maker_on = bool(status_bit & (1 << 1))
        is_eco_mode_on = bool(status_bit & (1 << 2))

        return RefrigeratorData(
            fridge_temp=fridge_temp,
            freezer_temp=freezer_temp,
            door_open=bool(door_open),
            is_power_on=is_power_on,
            is_ice_maker_on=is_ice_maker_on,
            is_eco_mode_on=is_eco_mode_on
        )
