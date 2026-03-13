from fastapi import FastAPI, Request, HTTPException
from binnary_pong_ping.parser.base import BaseParser
from binnary_pong_ping.parser.refrigerator import RefrigeratorParser
from binnary_pong_ping.parser.washer import WasherParser
from binnary_pong_ping.parser.air_conditioner import AirConditionerParser
from typing import Dict, Any

app = FastAPI(title="Binnary Pong AI HUB API")

# 최신 데이터를 저장할 메모리 저장소 (실제 서비스에서는 DB나 Redis를 사용합니다)
latest_device_data: Dict[int, Dict[str, Any]] = {
    0x01: {}, # 냉장고
    0x02: {}, # 세탁기
    0x03: {}  # 에어컨
}

@app.post("/parse-device-data")
async def parse_device_data(request: Request):
    """
    AI HUB(에뮬레이터)로부터 바이너리 데이터를 수신하여 파싱하고 저장합니다.
    """
    raw_data = await request.body()
    if not raw_data:
        raise HTTPException(status_code=400, detail="바이너리 데이터가 없습니다.")

    try:
        header, _ = BaseParser.parse_header(raw_data)
        
        if header.device_type == 0x01:
            result = RefrigeratorParser.parse(raw_data)
        elif header.device_type == 0x02:
            result = WasherParser.parse(raw_data)
        elif header.device_type == 0x03:
            result = AirConditionerParser.parse(raw_data)
        else:
            raise HTTPException(status_code=400, detail=f"알 수 없는 장치 타입: {hex(header.device_type)}")

        # 파싱 결과를 메모리에 저장
        parsed_result = {
            "header": {
                "magic": header.magic.decode(),
                "device_type": header.device_type,
                "length": header.length
            },
            "payload": result
        }
        latest_device_data[header.device_type] = parsed_result
        
        return parsed_result

    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

@app.get("/latest-data/{device_type}")
async def get_latest_data(device_type: int):
    """
    특정 장치의 최신 파싱 데이터를 조회합니다. (대시보드용)
    """
    data = latest_device_data.get(device_type)
    if not data or not data.get("payload"):
        return {"status": "no_data", "message": "아직 수신된 데이터가 없습니다."}
    return data

@app.get("/health")
def health_check():
    return {"status": "ok"}
