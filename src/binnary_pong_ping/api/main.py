from fastapi import FastAPI, Request, HTTPException
from binnary_pong_ping.parser.base import BaseParser
from binnary_pong_ping.parser.refrigerator import RefrigeratorParser
from binnary_pong_ping.parser.washer import WasherParser
from binnary_pong_ping.parser.air_conditioner import AirConditionerParser
from binnary_pong_ping.diagnostics.engine import DiagnosticsEngine
from typing import Dict, Any, List

app = FastAPI(title="Binnary Pong AI HUB API (with ML Diagnostics)")

# 최신 데이터 및 이력 저장소 (최근 100개 데이터 유지)
HISTORY_LIMIT = 100
device_histories: Dict[int, List[Dict[str, Any]]] = {0x01: [], 0x02: [], 0x03: []}
latest_device_data: Dict[int, Dict[str, Any]] = {0x01: {}, 0x02: {}, 0x03: {}}

# 진단 엔진 인스턴스
diag_engine = DiagnosticsEngine(min_samples=20)

@app.post("/parse-device-data")
async def parse_device_data(request: Request):
    """
    AI HUB(에뮬레이터)로부터 바이너리 데이터를 수신하여 파싱하고 이상 상태를 진단합니다.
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

        # 1. 딕셔너리 형태로 변환
        current_payload = result.__dict__ if hasattr(result, "__dict__") else result

        # 2. 지능형 진단 수행 (ML)
        history = device_histories[header.device_type]
        diagnostics = diag_engine.diagnose(current_payload, history, header.device_type)

        # 3. 데이터 및 이력 저장
        parsed_result = {
            "header": {
                "magic": header.magic.decode(),
                "device_type": header.device_type,
                "length": header.length
            },
            "payload": current_payload,
            "diagnostics": diagnostics
        }
        
        # 이력 업데이트 (학습용)
        history.append(current_payload)
        if len(history) > HISTORY_LIMIT:
            history.pop(0)
            
        latest_device_data[header.device_type] = parsed_result
        
        return parsed_result

    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

@app.get("/latest-data/{device_type}")
async def get_latest_data(device_type: int):
    """
    특정 장치의 최신 파싱 및 진단 데이터를 조회합니다.
    """
    data = latest_device_data.get(device_type)
    if not data or not data.get("payload"):
        return {"status": "no_data", "message": "아직 수신된 데이터가 없습니다."}
    return data

@app.get("/health")
def health_check():
    return {"status": "ok"}
