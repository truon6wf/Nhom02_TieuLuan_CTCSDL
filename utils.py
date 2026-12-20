"""Hàm thu thập, kiểm tra dữ liệu và mô hình học máy Steam của Nhóm 02."""
from datetime import datetime, timezone
import numpy as np
import pandas as pd
import requests
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.metrics import (accuracy_score, f1_score, precision_score,
                             recall_score, roc_auc_score, silhouette_score)
from sklearn.preprocessing import StandardScaler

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
def evaluate_classifier(models, X_train, y_train, X_test, y_test):
    """Nguyễn Hồng Quân – Huấn luyện các mô hình trên train, đánh giá trên test."""
    rows, preds = [], {}
    for name, model in models.items():
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        proba = model.predict_proba(X_test)[:, 1]
        preds[name] = pred
        rows.append({
            "Model": name,
            "Accuracy": accuracy_score(y_test, pred),
            "Precision": precision_score(y_test, pred, zero_division=0),
            "Recall": recall_score(y_test, pred, zero_division=0),
            "F1": f1_score(y_test, pred, zero_division=0),
            "ROC_AUC": roc_auc_score(y_test, proba),
        })
    return pd.DataFrame(rows).round(3), preds, models


def prepare_and_cluster(data, variables, tag, out, random_state=42):
    """Nguyễn Hồng Quân – Log1p, chuẩn hóa, chạy K-Means và Ward với k từ 2 đến 6."""
    z = data[variables].copy()
    for col in variables:
        if col != "positive_rate":
            z[col] = np.log1p(z[col])
    z = StandardScaler().fit_transform(z)

    rows = []
    for k in range(2, 7):
        candidates = [
            ("KMeans", KMeans(k, n_init=20, random_state=random_state)),
            ("Ward", AgglomerativeClustering(k, linkage="ward")),
        ]
        for name, algo in candidates:
            labels = algo.fit_predict(z)
            rows.append({
                "algo": name, "k": k,
                "silhouette": round(silhouette_score(z, labels), 3),
                "sizes": np.bincount(labels).tolist(),
            })
    result = pd.DataFrame(rows)
    print(f"\nSilhouette - {tag} (n = {len(data)}):")
    print(result.to_string(index=False))
    result.to_csv(out / f"rq5_silhouette_{tag}.csv", index=False)
    return z, result



from scipy.stats import spearmanr
GENRE_ORDER = ["Action","Adventure","RPG","Strategy","Simulation"]

def tom_tat_theo_nhom(data, cot, thu_tu=GENRE_ORDER):
    """Nguyễn Tất Lợi – Tóm tắt cột số `cot` theo từng sample_genre: số game, Q1, median, Q3, IQR."""
    bang = data.groupby("sample_genre")[cot].describe()       # describe() cho count, mean, 25%, 50%, 75%...
    bang = bang[["count", "25%", "50%", "75%"]]                # chỉ giữ 4 cột cần dùng
    bang.columns = ["so_game", "Q1", "median", "Q3"]           # đổi tên cột cho dễ đọc
    bang["IQR"] = bang["Q3"] - bang["Q1"]                      # khoảng tứ phân vị
    bang["so_game"] = bang["so_game"].astype(int)              # số game là số nguyên
    return bang.reindex(thu_tu).round(1)                  # sắp đúng thứ tự thể loại, làm tròn 1 số


def tinh_spearman(data, cot_x, cot_y):
    """Nguyễn Tất Lợi – Tính tương quan Spearman giữa 2 cột, bỏ các dòng bị trống. Trả về dict."""
    sach = data[[cot_x, cot_y]].dropna()                       # dropna(): bỏ dòng có giá trị trống
    rho, p = spearmanr(sach[cot_x], sach[cot_y])
    return {"rho": round(float(rho), 3), "p_value": float(p), "n": len(sach)}


