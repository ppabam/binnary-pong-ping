import struct

# 테스트 데이터 (tests/test_performance.py 에서 가져옴)
REFRIGERATOR_DATA = b'BP\x01\x04\x04\xf1\x00\x03'

def practice_binary_debugging():
    print("=== 🚀 바이너리 데이터 디버깅 파이썬 내장 무기들 ===")
    
    # 1. 보기 좋게 헥스(Hex) 스팅으로 출력하기
    # bytes.hex(sep=' ') 는 파이썬 3.8부터 지원되는 초강력 내장 함수입니다.
    # 복잡하게 반복문을 돌리지 않고도 한눈에 패킷 구조를 띄어쓰기로 볼 수 있습니다.
    print(f"\n1. 헥스 덤프: {REFRIGERATOR_DATA.hex(' ').upper()}")
    # 출력: 42 50 01 04 04 F1 00 03
    
    # 2. 개별 바이트를 2진수(Binary) 문자열로 쪼개 보기
    # format(b, '08b') 또는 f"{b:08b}" 를 쓰면 비트마스킹 오류 잡을 때 최고입니다.
    binary_strings = [f"{b:08b}" for b in REFRIGERATOR_DATA]
    print(f"\n2. 2진수 형태 (리스트 컴프리헨션): {binary_strings}")
    
    # 3. 제로 카피(Zero-copy) 슬라이싱: memoryview
    # 바이너리를 자를 때(data[2:5]) 새로운 bytes 객체를 만들지 않아서
    # 1초에 수십만 건을 파싱하는 백엔드에서 메모리 할당 병목을 없애줍니다.
    mv = memoryview(REFRIGERATOR_DATA)
    header_magic = mv[:2]
    device_type = mv[2]
    payload = mv[3:]
    print(f"\n3. Memoryview 매직헤더: {bytes(header_magic)} (메모리 제로카피!)")
    print(f"   디바이스 타입 (int): {device_type}")
    
    # 4. 은근히 편리한 int.from_bytes()
    # struct 도 좋지만, 단일 정수형(Endianness 포함)을 뽑아야 할 때는 이게 제일 직관적입니다.
    temp_bytes = payload[0:2] # b'\x04\x04'
    temp_val_little = int.from_bytes(temp_bytes, byteorder='little', signed=True)
    print(f"\n4. bytes -> int 직달: {temp_val_little}")
    
    # 5. 비트 플래그 디버깅 (dataclass 플래그 파싱 시)
    # refrigerator.py 에 있는 상태 비트(0xf1 = 241)를 뜯어보는 방법
    status_bit = payload[2] # 0xf1 (241)
    print(f"\n5. 비트 플래그 분석 (원시값: {hex(status_bit)} / {bin(status_bit)})")
    
    # f-string의 '=' 연산자를 쓰면 변수명과 값을 동시에 출력해줍니다 (파이썬 3.8+)
    power_on = bool(status_bit & (1 << 0))
    ice_maker = bool(status_bit & (1 << 1))
    eco_mode = bool(status_bit & (1 << 2))
    
    print(f"   - {power_on=}")
    print(f"   - {ice_maker=}")
    print(f"   - {eco_mode=}")

if __name__ == "__main__":
    practice_binary_debugging()
