from sklearn.linear_model import LinearRegression
import numpy as np
from datetime import timedelta

class ForecastModel:
    def __init__(self, window=50):
        self.window = window

    def forecast_from_readings(self, readings, steps=12):
        # readings: lista de MotorReading ordenados por timestamp asc
        if not readings:
            return [], []
        # usar apenas power_kw e timestamps
        data = [(r.timestamp, r.power_kw) for r in readings if r.power_kw is not None]
        if len(data) < 3:
            # pouco dado -> repetir último valor
            last_t = data[-1][0]
            return [last_t + timedelta(minutes=i+1) for i in range(steps)], [data[-1][1]]*steps

        times = np.array([ (t - data[0][0]).total_seconds() for t, _ in data ]).reshape(-1,1)
        values = np.array([v for _, v in data])

        # pegar janela final
        X = times[-self.window:]
        y = values[-self.window:]

        model = LinearRegression()
        model.fit(X, y)

        last_time = times[-1,0]
        future_times = np.array([last_time + (i+1)* (times[-1,0] - times[-2,0]) if len(times)>1 else last_time + (i+1)*60 for i in range(steps)])
        preds = model.predict(future_times.reshape(-1,1))

        base_dt = data[-1][0]
        dt_step = (data[-1][0] - data[-2][0]) if len(data)>1 else timedelta(seconds=60)
        future_datetimes = [ base_dt + (i+1)*dt_step for i in range(steps) ]

        return future_datetimes, preds.tolist()