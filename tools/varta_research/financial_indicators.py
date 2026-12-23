"""Financial indicators using daily VAvg/WAP, never daily close, for moving averages.

This module accepts user-supplied/licensed CSV data only. It does not scrape NSE/BSE.
"""
from __future__ import annotations

from collections.abc import Iterable
import pandas as pd


def daily_wap_moving_averages(
    frame: pd.DataFrame,
    windows: Iterable[int] = (20, 50, 100),
    *,
    date_col: str = "Date",
    wap_col: str = "VAvg",
) -> pd.DataFrame:
    """Return a date-sorted copy with rolling means calculated from daily WAP/VAvg.

    The close column is deliberately not used. Missing WAP values remain missing;
    no close-price fallback or forward-fill is permitted.
    """
    if date_col not in frame.columns or wap_col not in frame.columns:
        raise ValueError(f"Required columns: {date_col!r} and {wap_col!r}; daily close is not a substitute for WAP")
    result = frame.copy()
    result[date_col] = pd.to_datetime(result[date_col], errors="raise")
    result[wap_col] = pd.to_numeric(result[wap_col], errors="coerce")
    if result[wap_col].isna().any():
        raise ValueError(f"{wap_col} contains missing or non-numeric observations")
    if (result[wap_col] <= 0).any():
        raise ValueError(f"{wap_col} must contain positive prices")
    clean_windows = tuple(int(w) for w in windows)
    if not clean_windows or any(w <= 0 for w in clean_windows):
        raise ValueError("windows must contain positive integers")
    result = result.sort_values(date_col, kind="stable").reset_index(drop=True)
    for window in clean_windows:
        result[f"WAP_MA_{window}"] = result[wap_col].rolling(window=window, min_periods=window).mean()
    result.attrs["moving_average_basis"] = f"daily {wap_col} (WAP/VAvg); close price not used"
    return result


def load_daily_market_csv(path: str) -> pd.DataFrame:
    """Load a local/licensed daily market CSV and require a WAP/VAvg field."""
    frame = pd.read_csv(path)
    if "VAvg" not in frame.columns:
        raise ValueError("Input must contain daily VAvg/WAP; close-only files are not accepted")
    return frame
