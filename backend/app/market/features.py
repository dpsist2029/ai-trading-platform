import numpy as np
import pandas as pd


def build_ohlcv_features(candles: pd.DataFrame) -> pd.DataFrame:
    df = candles.copy()
    df["return_1"] = df["close"].pct_change()
    df["log_volume"] = np.log1p(df["volume"])
    df["spread_hl"] = (df["high"] - df["low"]) / df["close"]
    return df.dropna()
