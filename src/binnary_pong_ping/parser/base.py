import struct
from dataclasses import dataclass
from typing import Tuple

@dataclass
class Header:
    magic: bytes    # char[2]
    device_type: int # uint8
    length: int     # uint8

class BaseParser:
    """
    바이너리 데이터를 파싱하는 기본 클래스.
    공통 헤더를 처리하고, 자식 클래스에서 페이로드를 처리하도록 함.
    """
    HEADER_FORMAT = "<2sBB"  # Little Endian, char[2], uint8, uint8
    HEADER_SIZE = struct.calcsize(HEADER_FORMAT)

    @classmethod
    def parse_header(cls, data: bytes) -> Tuple[Header, bytes]:
        """
        데이터에서 공통 헤더를 추출하고 남은 페이로드를 반환합니다.
        """
        if len(data) < cls.HEADER_SIZE:
            raise ValueError(f"데이터 길이가 너무 짧습니다 (최소 {cls.HEADER_SIZE} 바이트 필요)")

        magic, device_type, length = struct.unpack(cls.HEADER_FORMAT, data[:cls.HEADER_SIZE])
        
        if magic != b'BP':
            raise ValueError(f"유효하지 않은 Magic Number: {magic}")

        return Header(magic, device_type, length), data[cls.HEADER_SIZE:]
