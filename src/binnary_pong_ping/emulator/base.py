import struct

class BaseEmulator:
    """
    바이너리 패킷의 공통 헤더를 생성하는 기본 에뮬레이터 클래스.
    """
    HEADER_FORMAT = "<2sBB"  # Little Endian, char[2], uint8, uint8
    MAGIC_NUMBER = b'BP'

    @classmethod
    def pack_header(cls, device_type: int, payload_length: int) -> bytes:
        """
        공통 헤더(Magic, Type, Length)를 바이너리로 패킹합니다.
        """
        return struct.pack(cls.HEADER_FORMAT, cls.MAGIC_NUMBER, device_type, payload_length)
