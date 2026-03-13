from fastapi import FastAPI, Request, HTTPException
from binnary_pong_ping.parser.base import BaseParser
from binnary_pong_ping.parser.refrigerator import RefrigeratorParser
from binnary_pong_ping.parser.washer import WasherParser
from binnary_pong_ping.parser.air_conditioner import AirConditionerParser

app = FastAPI(title="Binnary Pong AI HUB API")

@app.post("/parse-device-data")
async def parse_device_data(request: Request):
    """
    AI HUB로부터 바이너리 데이터를 수신하여 파싱 결과를 반환합니다.
    - Content-Type: application/octet-stream
    """
    # 1. 원시 바이너리 데이터 수신
    raw_data = await request.body()
    
    if not raw_data:
        raise HTTPException(status_code=400, detail="바이너리 데이터가 없습니다.")

    try:
        # 2. 공통 헤더 먼저 분석
        header, _ = BaseParser.parse_header(raw_data)
        
        # 3. 장치 타입에 따라 분기 파싱
        if header.device_type == 0x01:  # 냉장고
            result = RefrigeratorParser.parse(raw_data)
        elif header.device_type == 0x02:  # 세탁기
            result = WasherParser.parse(raw_data)
        elif header.device_type == 0x03:  # 에어컨
            result = AirConditionerParser.parse(raw_data)
        else:
            raise HTTPException(status_code=400, detail=f"알 수 없는 장치 타입: {hex(header.device_type)}")

        return {
            "header": {
                "magic": header.magic.decode(),
                "device_type": header.device_type,
                "length": header.length
            },
            "payload": result
        }

    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"파싱 중 오류 발생: {str(e)}")

@app.get("/health")
def health_check():
    return {"status": "ok"}
