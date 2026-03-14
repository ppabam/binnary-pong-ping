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
    # 최적화: struct 객체를 미리 컴파일하여 반복 파싱 속도 향상
    PAYLOAD_STRUCT = struct.Struct("<BBBBB")
    PAYLOAD_SIZE = PAYLOAD_STRUCT.size

    # 비트 마스크 상수 정의
    MASK_POWER = (1 << 0)
    MASK_ECO_MODE = (1 << 1)
    MASK_SWING = (1 << 2)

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

        set_temp, current_temp, mode, fan_speed, status_bit = cls.PAYLOAD_STRUCT.unpack(payload[:cls.PAYLOAD_SIZE])

        return AirConditionerData(
            set_temp=set_temp,
            current_temp=current_temp,
            mode=mode,
            fan_speed=fan_speed,
            is_power_on=bool(status_bit & cls.MASK_POWER),
            is_eco_mode_on=bool(status_bit & cls.MASK_ECO_MODE),
            is_swing_on=bool(status_bit & cls.MASK_SWING)
        )
