"""Financial indicators using daily VAvg/WAP, never daily close, for moving averages.

This module accepts user-supplied/licensed CSV data only. It does not scrape NSE/BSE.
"""
from __future__ import annotations

from collections.abc import Iterable
import html
import math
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
    raw_windows = tuple(windows)
    if len(raw_windows) == 0:
        raise ValueError("windows must contain positive integers")
    clean_windows: list[int] = []
    for raw_window in raw_windows:
        if isinstance(raw_window, bool):
            raise ValueError("windows must contain positive integers")
        try:
            window = int(raw_window)
        except (TypeError, ValueError, OverflowError) as exc:
            raise ValueError("windows must contain positive integers") from exc
        if window <= 0 or (isinstance(raw_window, float) and not raw_window.is_integer()):
            raise ValueError("windows must contain positive integers")
        clean_windows.append(window)

    result = frame.copy()
    result[date_col] = pd.to_datetime(result[date_col], errors="raise")
    if result[date_col].duplicated().any():
        raise ValueError("daily WAP input must contain one observation per date")
    result[wap_col] = pd.to_numeric(result[wap_col], errors="coerce")
    if result[wap_col].isna().any():
        raise ValueError(f"{wap_col} contains missing or non-numeric observations")
    if (result[wap_col] <= 0).any():
        raise ValueError(f"{wap_col} must contain positive prices")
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



def render_wap_chart_svg(
    frame: pd.DataFrame,
    *,
    title: str = "Daily WAP / VAvg and rolling averages",
    date_col: str = "Date",
    wap_col: str = "VAvg",
    ma_columns: Iterable[str] | None = None,
    width: int = 960,
    height: int = 480,
) -> str:
    """Render a deterministic dependency-free SVG using daily WAP/VAvg only.

    Only the WAP series and explicitly named WAP_MA_* columns are plotted.
    A Close/ClosePrice column is ignored and can never become a chart series.
    Missing moving-average warm-up observations are omitted from their path.
    """
    if date_col not in frame.columns or wap_col not in frame.columns:
        raise ValueError("chart requires Date and daily VAvg/WAP columns")
    if (isinstance(width, bool) or not isinstance(width, int) or width < 320
            or isinstance(height, bool) or not isinstance(height, int) or height < 240):
        raise ValueError("chart dimensions must be integers of at least 320x240")
    selected = list(ma_columns) if ma_columns is not None else sorted(
        column for column in frame.columns if isinstance(column, str)
        and column.startswith("WAP_MA_")
    )
    if any(column not in frame.columns or not column.startswith("WAP_MA_")
           for column in selected):
        raise ValueError("only existing WAP_MA_* columns may be charted")
    if len(selected) > 5:
        raise ValueError("at most five WAP moving-average series may be charted")
    data = frame[[date_col, wap_col, *selected]].copy()
    data[date_col] = pd.to_datetime(data[date_col], errors="raise")
    data[wap_col] = pd.to_numeric(data[wap_col], errors="coerce")
    if data[wap_col].isna().any() or (data[wap_col] <= 0).any():
        raise ValueError("daily VAvg/WAP observations must be positive numeric values")
    for column in selected:
        data[column] = pd.to_numeric(data[column], errors="coerce")
        valid = data[column].dropna()
        if valid.empty or not all(math.isfinite(float(value)) and float(value) > 0
                                  for value in valid):
            raise ValueError(f"{column} must contain positive finite values")
    data = data.sort_values(date_col, kind="stable").reset_index(drop=True)
    if len(data) < 2 or len(data) > 2000:
        raise ValueError("chart requires between 2 and 2000 daily observations")

    series = [wap_col, *selected]
    values = [
        float(value)
        for column in series
        for value in data[column].dropna().tolist()
    ]
    low, high = min(values), max(values)
    span = high - low or max(abs(high) * 0.05, 1.0)
    low -= span * 0.08
    high += span * 0.08
    left, right, top, bottom = 76, width - 28, 32, height - 62
    plot_width, plot_height = right - left, bottom - top

    def point(index: int, value: float) -> tuple[float, float]:
        x = left + (index / (len(data) - 1)) * plot_width
        y = bottom - ((value - low) / (high - low)) * plot_height
        return x, y

    palette = {
        wap_col: "#2563eb",
        **{column: color for column, color in zip(
            selected, ("#dc2626", "#059669", "#9333ea", "#d97706", "#0891b2")
        )},
    }
    paths: list[str] = []
    legend: list[str] = []
    for column in series:
        segments: list[str] = []
        current: list[str] = []
        for index, value in enumerate(data[column].tolist()):
            if pd.isna(value):
                if current:
                    segments.append(" ".join(current))
                    current = []
                continue
            x, y = point(index, float(value))
            current.append(f"{x:.2f},{y:.2f}")
        if current:
            segments.append(" ".join(current))
        for segment in segments:
            paths.append(
                f'<polyline fill="none" stroke="{palette[column]}" '
                f'stroke-width="2" points="{segment}"/>'
            )
        legend.append(
            f'<text x="{left + series.index(column) * 170}" y="{height - 20}" '
            f'font-size="12" fill="{palette[column]}">{html.escape(column)}</text>'
        )

    grid = []
    for tick in range(5):
        y = top + tick * plot_height / 4
        value = high - tick * (high - low) / 4
        grid.append(
            f'<line x1="{left}" y1="{y:.2f}" x2="{right}" y2="{y:.2f}" '
            f'stroke="#d1d5db" stroke-width="1"/>'
            f'<text x="{left - 8}" y="{y + 4:.2f}" text-anchor="end" '
            f'font-size="11" fill="#374151">{value:.2f}</text>'
        )
    dates = data[date_col].dt.strftime("%Y-%m-%d")
    x_labels = []
    for index in sorted({0, len(data) // 2, len(data) - 1}):
        x, _ = point(index, low)
        x_labels.append(
            f'<text x="{x:.2f}" y="{bottom + 22}" text-anchor="middle" '
            f'font-size="11" fill="#374151">{dates.iloc[index]}</text>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" '
        f'aria-label="{html.escape(title, quote=True)}">'
        f'<title>{html.escape(title)}</title>'
        f'<rect width="100%" height="100%" fill="#ffffff"/>'
        f'<text x="{left}" y="20" font-size="15" font-weight="600" '
        f'fill="#111827">{html.escape(title)}</text>'
        + "".join(grid) + "".join(paths) + "".join(x_labels) + "".join(legend)
        + "</svg>"
    )
