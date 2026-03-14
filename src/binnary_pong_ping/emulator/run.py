import time
import requests
from binnary_pong_ping.emulator.generator import DeviceDataGenerator

API_URL = "http://localhost:8000/parse-device-data"

def run_emulator(device_type: str, interval: float = 1.0):
    """
    지정된 기기의 바이너리 데이터를 생성하여 FastAPI로 전송합니다.
    """
    print(f"🚀 {device_type} 에뮬레이터 시작 (간격: {interval}s)...")
    
    # 가전별 제너레이터 선택
    if device_type == "냉장고":
        stream = DeviceDataGenerator.refrigerator_stream(interval)
    elif device_type == "세탁기":
        stream = DeviceDataGenerator.washer_stream(interval)
    else:
        stream = DeviceDataGenerator.air_conditioner_stream(interval)

    try:
        for binary_data in stream:
            # API 전송
            try:
                response = requests.post(
                    API_URL, 
                    data=binary_data, 
                    headers={"Content-Type": "application/octet-stream"}
                )
                if response.status_code == 200:
                    data = response.json()
                    print(f"✅ 전송 성공: {data['payload']}")
                else:
                    print(f"❌ 전송 실패: {response.text}")
            except requests.exceptions.ConnectionError:
                print("⚠️ FastAPI 서버가 꺼져 있습니다. 서버를 먼저 실행해주세요.")
            
    except KeyboardInterrupt:
        print("\n👋 에뮬레이터를 종료합니다.")

if __name__ == "__main__":
    import sys
    device = sys.argv[1] if len(sys.argv) > 1 else "냉장고"
    run_emulator(device)
