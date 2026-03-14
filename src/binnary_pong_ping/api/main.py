from fastapi import FastAPI, Request, HTTPException
from binnary_pong_ping.parser.base import BaseParser
from binnary_pong_ping.parser.refrigerator import RefrigeratorParser
from binnary_pong_ping.parser.washer import WasherParser
from binnary_pong_ping.parser.air_conditioner import AirConditionerParser
from binnary_pong_ping.diagnostics.engine import DiagnosticsEngine
from binnary_pong_ping.storage.manager import MedallionStorageManager
from typing import Dict, Any, List

app = FastAPI(title="Binnary Pong AI HUB API (with Medallion Architecture)")

# 저장소 매니저 초기화
storage_mgr = MedallionStorageManager()

# 실시간 최신 데이터 저장소 (메모리)
latest_device_data: Dict[int, Dict[str, Any]] = {0x01: {}, 0x02: {}, 0x03: {}}
device_histories: Dict[int, List[Dict[str, Any]]] = {0x01: [], 0x02: [], 0x03: []}

# 진단 엔진
diag_engine = DiagnosticsEngine(min_samples=20)

@app.post("/parse-device-data")
async def parse_device_data(request: Request):
    """
    AI HUB로부터 데이터를 수신하여 파싱, 진단 및 메달리온 레이어별 저장을 수행합니다.
    """
    raw_data = await request.body()
    if not raw_data:
        raise HTTPException(status_code=400, detail="바이너리 데이터가 없습니다.")

    try:
        # 1. 헤더 분석 및 파싱
        header, _ = BaseParser.parse_header(raw_data)
        
        if header.device_type == 0x01:
            result = RefrigeratorParser.parse(raw_data)
        elif header.device_type == 0x02:
            result = WasherParser.parse(raw_data)
        elif header.device_type == 0x03:
            result = AirConditionerParser.parse(raw_data)
        else:
            raise HTTPException(status_code=400, detail=f"알 수 없는 장치 타입: {hex(header.device_type)}")

        current_payload = result.__dict__ if hasattr(result, "__dict__") else result

        # 2. 지능형 진단 (ML)
        history = device_histories[header.device_type]
        diagnostics = diag_engine.diagnose(current_payload, history, header.device_type)

        # 3. 메달리온 파이프라인 실행 (Bronze -> Silver -> Gold)
        storage_mgr.process_pipeline(raw_data, current_payload, header.device_type, diagnostics)

        # 4. 실시간 상태 업데이트 (메모리)
        parsed_result = {
            "header": {
                "magic": header.magic.decode(),
                "device_type": header.device_type,
                "length": header.length
            },
            "payload": current_payload,
            "diagnostics": diagnostics
        }
        
        history.append(current_payload)
        if len(history) > 100: history.pop(0)
        latest_device_data[header.device_type] = parsed_result
        
        return parsed_result

    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

@app.get("/latest-data/{device_type}")
async def get_latest_data(device_type: int):
    return latest_device_data.get(device_type, {"status": "no_data"})

@app.get("/health")
def health_check():
    return {"status": "ok"}
