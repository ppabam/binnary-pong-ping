import numpy as np
from sklearn.ensemble import IsolationForest
from typing import List, Dict, Any

class DiagnosticsEngine:
    """
    머신러닝(Isolation Forest)을 기반으로 가전제품의 이상 상태를 탐지하는 엔진.
    """
    def __init__(self, min_samples: int = 20):
        # 이상치 비율(contamination)을 5%로 설정
        self.model = IsolationForest(contamination=0.05, random_state=42)
        self.min_samples = min_samples
        self.is_trained = False

    def _prepare_data(self, history: List[Dict[str, Any]], device_type: int) -> np.ndarray:
        """
        이력 데이터에서 학습에 필요한 특성(Features)을 추출합니다.
        """
        features = []
        for entry in history:
            if device_type == 0x01: # 냉장고
                features.append([entry["fridge_temp"], entry["freezer_temp"], int(entry["door_open"])])
            elif device_type == 0x02: # 세탁기
                features.append([entry["spin_speed"], int(entry["is_running"])])
            elif device_type == 0x03: # 에어컨
                features.append([entry["set_temp"], entry["current_temp"], entry["mode"]])
        
        return np.array(features)

    def diagnose(self, current_data: Dict[str, Any], history: List[Dict[str, Any]], device_type: int) -> Dict[str, Any]:
        """
        현재 수신된 데이터와 이력을 바탕으로 이상 여부를 진단합니다.
        """
        # 1. 데이터가 충분하지 않으면 진단 보류 (기본 정상 반환)
        if len(history) < self.min_samples:
            return {"is_anomaly": False, "score": 0.0, "message": "데이터 수집 중 (학습 대기)"}

        try:
            # 2. 데이터 준비 및 모델 학습
            X_train = self._prepare_data(history, device_type)
            self.model.fit(X_train)
            self.is_trained = True

            # 3. 현재 데이터 예측
            X_current = self._prepare_data([current_data], device_type)
            prediction = self.model.predict(X_current) # 1: 정상, -1: 이상
            score = self.model.decision_function(X_current)[0] # 음수일수록 이상치 확률 높음

            is_anomaly = bool(prediction[0] == -1)
            
            message = "⚠️ 이상 징후 감지!" if is_anomaly else "✅ 정상 상태"
            if is_anomaly:
                message += " (평소와 다른 패턴이 발견되었습니다)"

            return {
                "is_anomaly": is_anomaly,
                "score": float(score),
                "message": message
            }

        except Exception as e:
            return {"is_anomaly": False, "score": 0.0, "message": f"진단 오류: {str(e)}"}
