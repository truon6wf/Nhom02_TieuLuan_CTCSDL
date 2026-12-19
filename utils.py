"""Hàm thu thập và kiểm tra dữ liệu Steam của Nhóm 02."""
from datetime import datetime, timezone
import pandas as pd
import requests

API_URL = "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/"


def extract_target_genres(value, genres):
    """Nguyễn Nhật Trường – Lấy các thể loại mục tiêu theo thứ tự đã chọn."""
    if pd.isna(value):
        return []
    tokens = {x.strip() for x in value.split(",")}
    return [genre for genre in genres if genre in tokens]


def fetch_current_players(appid):
    """Nguyễn Nhật Trường – Lấy số người đang chơi theo AppID."""
    result = {"AppID": int(appid), "current_players": None,
              "api_collected_at": None, "api_status": "request_error", "http_status": None}
    try:
        response = requests.get(API_URL, params={"appid": int(appid)}, timeout=20)
        result["http_status"] = response.status_code
        if response.status_code == 200:
            data = response.json().get("response", {})
            players = data.get("player_count")
            result["api_status"] = "invalid_response"
            if type(players) == int and players >= 0 and data.get("result") == 1:
                result["current_players"] = players
                result["api_status"] = "success"
        elif response.status_code == 429:
            result["api_status"] = "rate_limit"
        else:
            result["api_status"] = "http_error"
    except requests.exceptions.Timeout:
        result["api_status"] = "timeout"
    except (requests.exceptions.RequestException, ValueError, AttributeError):
        result["api_status"] = "request_error"
    result["api_collected_at"] = datetime.now(timezone.utc).isoformat()
    return result


def classify_reviews(data):
    """Nguyễn Nhật Trường – Phân loại theo dấu hiệu dữ liệu đánh giá chưa được xác minh."""

    zero = data["total_reviews"].eq(0)

    fields = [
        "Peak CCU",
        "Average playtime forever",
        "Median playtime forever",
        "Discount",
        "User score"
    ]

    suspect = (
        zero
        & data["owners_status"].eq("zero_zero_unverified")
        & data["Tags"].isna()
        & data[fields].eq(0).all(axis=1)
    )

    status = pd.Series("recorded", index=data.index)

    status.loc[zero] = "zero_unverified"
    status.loc[suspect] = "suspected_missing"

    return status


def iqr_summary(series):
    """Nguyễn Nhật Trường – Đếm giá trị vượt hàng rào IQR, giữ nguyên dữ liệu."""
    x = series.dropna()
    q1, q3 = x.quantile([0.25, 0.75])
    iqr = q3 - q1
    low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    return {"n": len(x), "Q1": q1, "median": x.median(), "Q3": q3,
            "IQR": iqr, "lower": low, "upper": high,
            "outside": int(((x < low) | (x > high)).sum()), "max": x.max()}
