import os
import time
import pandas as pd
from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, DateTime
from sqlalchemy.orm import sessionmaker, declarative_base
from datetime import datetime
from typing import Dict, Any

Base = declarative_base()

# Gold Layer: SQLite Database Schema
class DeviceHistory(Base):
    __tablename__ = 'device_history'
    id = Column(Integer, primary_key=True, autoincrement=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    device_type = Column(Integer)
    payload_json = Column(String)  # 상세 데이터는 JSON으로 저장
    is_anomaly = Column(Boolean)
    anomaly_score = Column(Float)

class MedallionStorageManager:
    """
    Bronze, Silver, Gold 레이어별 데이터 저장을 관리하는 매니저.
    """
    def __init__(self, base_path: str = "data"):
        self.base_path = base_path
        self.bronze_path = os.path.join(base_path, "bronze")
        self.silver_path = os.path.join(base_path, "silver", "devices.parquet")
        self.gold_db_path = f"sqlite:///{os.path.join(base_path, 'gold', 'pong_ping.db')}"
        
        # DB 초기화 (Gold)
        self.engine = create_engine(self.gold_db_path)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def save_to_bronze(self, raw_data: bytes, device_type: int):
        """🥉 Bronze: 원시 바이너리 데이터 저장"""
        filename = f"{device_type}_{int(time.time()*1000)}.bin"
        filepath = os.path.join(self.bronze_path, filename)
        with open(filepath, "wb") as f:
            f.write(raw_data)

    def save_to_silver(self, parsed_data: Dict[str, Any], device_type: int):
        """🥈 Silver: 파싱된 데이터를 Parquet으로 누적 저장"""
        df_new = pd.DataFrame([parsed_data])
        df_new['device_type'] = device_type
        df_new['timestamp'] = datetime.utcnow()

        # 기존 파일이 있으면 읽어서 합침 (Append 방식 시뮬레이션)
        if os.path.exists(self.silver_path):
            df_existing = pd.read_parquet(self.silver_path)
            df_final = pd.concat([df_existing, df_new], ignore_index=True)
        else:
            df_final = df_new

        df_final.to_parquet(self.silver_path, index=False, engine='pyarrow')

    def save_to_gold(self, parsed_data: Dict[str, Any], device_type: int, diagnostics: Dict[str, Any]):
        """🥇 Gold: 최종 분석 데이터 DB 저장"""
        session = self.Session()
        import json
        
        new_entry = DeviceHistory(
            device_type=device_type,
            payload_json=json.dumps(parsed_data),
            is_anomaly=diagnostics.get("is_anomaly", False),
            anomaly_score=diagnostics.get("score", 0.0)
        )
        
        session.add(new_entry)
        session.commit()
        session.close()

    def process_pipeline(self, raw_data: bytes, parsed_data: Dict[str, Any], device_type: int, diagnostics: Dict[str, Any]):
        """전체 메달리온 파이프라인 실행"""
        self.save_to_bronze(raw_data, device_type)
        self.save_to_silver(parsed_data, device_type)
        self.save_to_gold(parsed_data, device_type, diagnostics)
