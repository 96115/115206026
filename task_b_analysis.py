code_content = '''import pandas as pd
import numpy as np
from scipy import stats

# 1. 讀取本機資料檔（請確認檔案與這支程式放在同一個資料夾）
# 若你的檔案是從 JASP 匯出的 CSV，請把下面這行改成：df = pd.read_csv("行統1151_範例問卷資料.csv")
file_path = "行統1151_範例問卷資料.xls"
df = pd.read_excel(file_path, sheet_name="行統「追求卓越」問卷資料")

# 2. 取出要分析的兩個變項並移除遺漏值
# q0002: 分組變項（1 = 生理男, 2 = 生理女）
# q0046: 依變項（1~4 分態度量表題）
data = df[["q0002", "q0046"]].dropna()

group1 = data[data["q0002"] == 1]["q0046"]
group2 = data[data["q0002"] == 2]["q0046"]

# 3. 計算各組描述統計
n1, n2 = len(group1), len(group2)
mean1, mean2 = group1.mean(), group2.mean()
sd1, sd2 = group1.std(ddof=1), group2.std(ddof=1)
se1, se2 = sd1 / np.sqrt(n1), sd2 / np.sqrt(n2)

print("=== 描述統計 ===")
print(f"組別 1 (生理男): n = {n1}, 平均數 = {mean1:.4f}, 標準差 = {sd1:.4f}, 標準誤 = {se1:.4f}")
print(f"組別 2 (生理女): n = {n2}, 平均數 = {mean2:.4f}, 標準差 = {sd2:.4f}, 標準誤 = {se2:.4f}")

# 4. 變異數同質性檢定（Levene's Test）
# scipy 預設 center='median'（即 Brown-Forsythe 檢定）
# JASP 預設 center='mean'（即經典 Levene 檢定）
lev_median_f, lev_median_p = stats.levene(group1, group2, center="median")
lev_mean_f, lev_mean_p = stats.levene(group1, group2, center="mean")

print("\\n=== 變異數同質性檢定 ===")
print(f"Python scipy 預設 (中位數為中心 / Brown-Forsythe): F = {lev_median_f:.4f}, p = {lev_median_p:.4f}")
print(f"經典 Levene (平均數為中心，與 JASP 相同):        F = {lev_mean_f:.4f}, p = {lev_mean_p:.4f}")

# 5. 獨立樣本 t 檢定（Student's t 與 Welch's t）
t_stud, p_stud = stats.ttest_ind(group1, group2, equal_var=True)
t_welch, p_welch = stats.ttest_ind(group1, group2, equal_var=False)
df_stud = n1 + n2 - 2
df_welch = (sd1**2 / n1 + sd2**2 / n2)**2 / (
    ((sd1**2 / n1)**2 / (n1 - 1)) + ((sd2**2 / n2)**2 / (n2 - 1))
)

# 6. 計算效果量 (Cohen's d)
sp = np.sqrt(((n1 - 1) * sd1**2 + (n2 - 1) * sd2**2) / (n1 + n2 - 2))
cohen_d = (mean1 - mean2) / sp

print("\\n=== 獨立樣本 t 檢定結果 ===")
print(f"Student's t: t = {t_stud:.4f}, df = {df_stud}, p = {p_stud:.4f}")
print(f"Welch's t:   t = {t_welch:.4f}, df = {df_welch:.4f}, p = {p_welch:.4f}")
print(f"Cohen's d:   {cohen_d:.4f}")
'''

with open("task_b_analysis.py", "w", encoding="utf-8") as f:
    f.write(code_content)

print("task_b_analysis.py created successfully.")