import struct
from dataclasses import dataclass
from .base import BaseParser

@dataclass
class AirConditionerData:
    set_temp: int
    current_temp: int
    mode: int
    fan_speed: int
    is_power_on: bool
    is_eco_mode_on: bool
    is_swing_on: bool

class AirConditionerParser(BaseParser):
    PAYLOAD_FORMAT = "<BBBBB"  # Little Endian, 5x uint8
    PAYLOAD_SIZE = struct.calcsize(PAYLOAD_FORMAT)

    @classmethod
    def parse(cls, data: bytes) -> AirConditionerData:
        """
        에어컨 바이너리 데이터를 파싱합니다.
        """
        header, payload = cls.parse_header(data)

        if header.device_type != 0x03:
            raise ValueError(f"에어컨 장치 타입이 아닙니다 (0x03 != {hex(header.device_type)})")

        if len(payload) < cls.PAYLOAD_SIZE:
             raise ValueError(f"에어컨 페이로드 길이가 너무 짧습니다 (필요: {cls.PAYLOAD_SIZE})")

        set_temp, current_temp, mode, fan_speed, status_bit = struct.unpack(
            cls.PAYLOAD_FORMAT, payload[:cls.PAYLOAD_SIZE]
        )

        # 비트 연산으로 상태값 추출
        is_power_on = bool(status_bit & (1 << 0))
        is_eco_mode_on = bool(status_bit & (1 << 1))
        is_swing_on = bool(status_bit & (1 << 2))

        return AirConditionerData(
            set_temp=set_temp,
            current_temp=current_temp,
            mode=mode,
            fan_speed=fan_speed,
            is_power_on=is_power_on,
            is_eco_mode_on=is_eco_mode_on,
            is_swing_on=is_swing_on
        )
