

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    ConfusionMatrixDisplay,
    silhouette_score,
)
from sklearn.inspection import permutation_importance
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.decomposition import PCA

d = pd.read_csv("steam_merged.csv")
print("Số dòng, số cột:", d.shape)





X_cols = [
    "Price",
    "release_year",
    "Required age",
    "is_action",
    "is_adventure",
    "is_rpg",
    "is_strategy",
    "is_simulation",
]
X = d[X_cols]
y = d["total_reviews"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


threshold = y_train.quantile(0.75)
y_train_bin = (y_train > threshold).astype(int)
y_test_bin = (y_test > threshold).astype(int)

print("\nNgưỡng P75 (train):", threshold)
print("Train lớp 1:", y_train_bin.sum(), f"({y_train_bin.mean():.1%})")
print("Test  lớp 1:", y_test_bin.sum(), f"({y_test_bin.mean():.1%})")

if y_train_bin.nunique() < 2 or y_test_bin.nunique() < 2:
    raise ValueError("Ngưỡng không tách được 2 lớp, hãy chọn ngưỡng khác từ train")


models = {
    "Dummy": Pipeline(
        [
            ("imputer", SimpleImputer(strategy="median")),
            ("model", DummyClassifier(strategy="stratified", random_state=42)),
        ]
    ),
    "LogReg": Pipeline(
        [
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            (
                "model",
                LogisticRegression(max_iter=1000, class_weight="balanced"),
            ),
        ]
    ),
    "RandomForest": Pipeline(
        [
            ("imputer", SimpleImputer(strategy="median")),
            (
                "model",
                RandomForestClassifier(
                    n_estimators=300,
                    min_samples_leaf=5,
                    class_weight="balanced",
                    random_state=42,
                ),
            ),
        ]
    ),
}


results = []
predictions = {}

for name, model in models.items():
    model.fit(X_train, y_train_bin)
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]
    predictions[name] = y_pred
    results.append(
        {
            "Model": name,
            "Accuracy": accuracy_score(y_test_bin, y_pred),
            "Precision": precision_score(y_test_bin, y_pred, zero_division=0),
            "Recall": recall_score(y_test_bin, y_pred),
            "F1": f1_score(y_test_bin, y_pred),
            "ROC_AUC": roc_auc_score(y_test_bin, y_prob),
        }
    )

metrics = pd.DataFrame(results).round(3)
print("\n", metrics)
metrics.to_csv("rq4_metrics.csv", index=False)


ax = metrics.set_index("Model")[["Precision", "Recall", "F1", "Accuracy"]].plot.bar(
    figsize=(8, 5), rot=0
)
ax.set_title(f"Chart 7. So sánh mô hình phân loại " f"(test, n={len(y_test)})")
ax.set_ylim(0, 1)
ax.set_ylabel("Điểm")
plt.tight_layout()
plt.savefig("chart7_metrics.png", dpi=150)
plt.close()

# --- Bước 6. Chart 8: confusion matrix + permutation importance ------
best = metrics[metrics["Model"] != "Dummy"].sort_values("F1").iloc[-1]["Model"]
print("\nMô hình tốt nhất:", best)

ConfusionMatrixDisplay(
    confusion_matrix(y_test_bin, predictions[best]), display_labels=["Thấp", "Cao"]
).plot(cmap="Blues")
plt.title(f"Chart 8a. Confusion matrix – {best}")
plt.tight_layout()
plt.savefig("chart8_confusion.png", dpi=150)
plt.close()

perm = permutation_importance(
    models[best], X_test, y_test_bin, scoring="f1", n_repeats=30, random_state=42
)
importance = pd.DataFrame(
    {"feature": X_cols, "mean": perm.importances_mean, "std": perm.importances_std}
).sort_values("mean")
print("\n", importance)
importance.to_csv("rq4_importance.csv", index=False)

plt.figure(figsize=(7, 4))
plt.barh(importance["feature"], importance["mean"], xerr=importance["std"])
plt.title(f"Chart 8b. Permutation importance (F1, test) – {best}")
plt.tight_layout()
plt.savefig("chart8_importance.png", dpi=150)
plt.close()



cluster_vars = [
    "Price",
    "total_reviews",
    "positive_rate",
    "current_players",
    "Average playtime forever",
]


def prepare_and_cluster(df, variables, tag):
    Z = df[variables].copy()
    for col in variables:
        if col != "positive_rate":
            Z[col] = np.log1p(Z[col])
    Z = StandardScaler().fit_transform(Z)

    rows = []
    for k in range(2, 7):
        algorithms = [
            ("KMeans", KMeans(n_clusters=k, n_init=20, random_state=42)),
            ("Agglomerative", AgglomerativeClustering(n_clusters=k, linkage="ward")),
        ]
        for algo_name, algo in algorithms:
            labels = algo.fit_predict(Z)
            rows.append(
                {
                    "algo": algo_name,
                    "k": k,
                    "silhouette": silhouette_score(Z, labels),
                    "sizes": np.bincount(labels).tolist(),
                    "inertia": getattr(algo, "inertia_", np.nan),
                }
            )

    table = pd.DataFrame(rows)
    print(f"\n[{tag}]\n", table)
    table.to_csv(f"rq5_silhouette_{tag}.csv", index=False)
    return Z, table



api_ok = d[d["api_status"] == "success"]
full = api_ok.dropna(subset=cluster_vars)
print(f"\nRQ5 giữ lại: {len(full)} / {len(d)} " f"({len(full) / len(d):.1%})")

Z, sil_table = prepare_and_cluster(full, cluster_vars, "main")


plt.figure(figsize=(7, 4))
for algo_name, group in sil_table.groupby("algo"):
    plt.plot(group["k"], group["silhouette"], marker="o", label=algo_name)
plt.xlabel("k")
plt.ylabel("Silhouette Score")
plt.title(f"Chart 9. Silhouette theo k (n={len(full)})")
plt.legend()
plt.tight_layout()
plt.savefig("chart9_silhouette.png", dpi=150)
plt.close()


vars_no_rate = [v for v in cluster_vars if v != "positive_rate"]
prepare_and_cluster(api_ok, vars_no_rate, "sensitivity_no_posrate")


K = 4
final_model = KMeans(n_clusters=K, n_init=20, random_state=42)
labels = final_model.fit_predict(Z)

result = full.copy()
result["cluster"] = labels
medians = result.groupby("cluster")[cluster_vars].median()
medians["n"] = result["cluster"].value_counts().sort_index()
print("\n", medians.round(2))
medians.to_csv("rq5_cluster_medians.csv")


pca = PCA(n_components=2, random_state=42).fit(Z)
pcs = pca.transform(Z)
var1, var2 = pca.explained_variance_ratio_ * 100

plt.figure(figsize=(7, 5))
scatter = plt.scatter(pcs[:, 0], pcs[:, 1], c=labels, cmap="tab10", s=10, alpha=0.7)
plt.legend(*scatter.legend_elements(), title="Cụm")
plt.xlabel(f"PC1 ({var1:.0f}%)")
plt.ylabel(f"PC2 ({var2:.0f}%)")
plt.title(f"Chart 10a. PCA – KMeans k={K}")
plt.tight_layout()
plt.savefig("chart10_pca.png", dpi=150)
plt.close()

z_means = (
    pd.DataFrame(Z, columns=cluster_vars)
    .assign(cluster=labels)
    .groupby("cluster")
    .mean()
)

plt.figure(figsize=(8, 3.5))
plt.imshow(z_means, cmap="RdBu_r", vmin=-2, vmax=2, aspect="auto")
plt.colorbar(label="z-score trung bình")
plt.xticks(range(len(cluster_vars)), cluster_vars, rotation=20)
plt.yticks(range(K), [f"Cụm {i} (n={medians['n'][i]})" for i in range(K)])
for i in range(K):
    for j in range(len(cluster_vars)):
        plt.text(
            j, i, f"{z_means.iloc[i, j]:.2f}", ha="center", va="center", fontsize=8
        )
plt.title("Chart 10b. Đặc trưng cụm (z-score sau log1p)")
plt.tight_layout()
plt.savefig("chart10_heatmap.png", dpi=150)
plt.close()

print("\nXong. Ảnh và CSV đã lưu trong thư mục chạy.")
