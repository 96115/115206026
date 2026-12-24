import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. 基本參數設定（方便寫進成果頁面）
SEED = 42            # 亂數種子，確保結果可重現
SCALE = 5.0          # 指數分配的尺度參數（即理論平均等待時間 = 5 分鐘，標準差也是 5 分鐘）
NUM_GROUPS = 1000    # 每種條件重複 1,000 組
SAMPLE_SIZES = [1, 5, 30]  # 每組抽樣數 (n)

rng = np.random.default_rng(SEED)

# 用來存放模擬結果的字典
results = {}

# 2. 進行抽樣模擬
for n in SAMPLE_SIZES:
    # 從平均數為 5 的指數分配中，抽出 (1000, n) 筆等待時間（單位：分鐘）
    wait_times = rng.exponential(scale=SCALE, size=(NUM_GROUPS, n))
    # 計算每一組（axis=1）的樣本平均等待時間
    sample_means = wait_times.mean(axis=1)
    results[f"n_{n}"] = sample_means

# 3. 整理成 DataFrame 並匯出 CSV
df = pd.DataFrame(results)
df.index.name = "group_id"
df.index += 1  # 組別編號從 1 到 1000
csv_filename = "clt_exponential_simulation.csv"
df.to_csv(csv_filename, encoding="utf-8-sig")
print(f"已匯出模擬資料：{csv_filename}")

# 4. 印出各組的敘述統計量與偏態係數（Skewness，用來量化「右偏變對稱」）
print("\n=== 各條件樣本平均數的敘述統計量 ===")
for n in SAMPLE_SIZES:
    col = df[f"n_{n}"]
    print(
        f"n = {n:2d} | 平均數 (Mean): {col.mean():.4f} | 標準差 (SD): {col.std(ddof=1):.4f} "
        f"| 理論標準誤: {SCALE / np.sqrt(n):.4f} | 偏態 (Skewness): {col.skew():.4f} "
        f"| 範圍: [{col.min():.2f}, {col.max():.2f}]"
    )

# 5. 繪製三張直方圖並列比較
fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), sharey=False)

titles = {
    1: "n = 1 (Single Wait Time - Right-Skewed)",
    5: "n = 5 (Sample Mean of 5 Customers)",
    30: "n = 30 (Sample Mean of 30 Customers)"
}
colors = ["#e07a5f", "#81b29a", "#3d405b"]

for ax, n, color in zip(axes, SAMPLE_SIZES, colors):
    data = df[f"n_{n}"]

    ax.hist(data, bins=25, color=color, edgecolor="white", alpha=0.88)
    # 畫出理論母體平均數 5.0 分鐘的虛線作為對照
    ax.axvline(SCALE, color="red", linestyle="--", linewidth=1.6, label=f"Population Mean = {SCALE:.1f} min")

    ax.set_title(titles[n], fontsize=12, fontweight="bold")
    ax.set_xlabel("Sample Mean Wait Time (minutes)", fontsize=10)
    ax.set_ylabel("Frequency (out of 1,000 groups)", fontsize=10)
    ax.set_xlim(0, 25)  # 固定 X 軸為 0~25 分鐘，方便肉眼比較集中程度與形狀
    ax.legend(loc="upper right", fontsize=9)
    ax.grid(axis="y", linestyle=":", alpha=0.5)

plt.suptitle(
    "Central Limit Theorem: Customer Wait Time (Exponential, mean=5 min, 1,000 Groups, Seed=42)",
    fontsize=14,
    fontweight="bold",
    y=1.02
)
plt.tight_layout()

# 儲存高解析度圖片
img_filename = "clt_exponential_histograms.png"
plt.savefig(img_filename, dpi=300, bbox_inches="tight")
print(f"已儲存圖表：{img_filename}")
plt.show()