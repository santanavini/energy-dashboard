from flask import current_app
import os
import pandas as pd
from models import db, MotorReading
from datetime import datetime

CONVERSION_FACTOR = 1000.0

def ingest_csv_to_db(csv_path: str = None):
    if csv_path is None:
        csv_path = os.path.join(current_app.root_path, "data", "simulacao_esp32_potenciometros.csv")

    if not os.path.exists(csv_path):
        print(f"❌ Arquivo não encontrado: {csv_path}")
        return 0

    df = pd.read_csv(csv_path)

    if "total" in df.columns:
        df["power_kw"] = df["total"].astype(float) / CONVERSION_FACTOR
    else:
        df["power_kw"] = 0.0

    df["timestamp"] = pd.to_datetime(df["timestamp"], format="%Y-%m-%dT%H:%M:%S.%f", errors="coerce")

    motor_id_padrao = "TotalSystem"
    inserted = 0
    for _, row in df.iterrows():
        if pd.isna(row["timestamp"]):
            continue
        mr = MotorReading(
            timestamp=row["timestamp"].to_pydatetime(),
            motor_id=motor_id_padrao,
            voltage=0.0,
            current=0.0,
            power_kw=row["power_kw"],
        )
        db.session.add(mr)
        inserted += 1

    try:
        db.session.commit()
        print(f"✅ {inserted} registros inseridos do CSV {csv_path}")
    except Exception as e:
        db.session.rollback()
        print(f"❌ Erro ao salvar no banco: {e}")
        inserted = 0

    return inserted
