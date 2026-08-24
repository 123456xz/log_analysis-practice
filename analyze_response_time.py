import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_csv("server_log.csv")

print("响应时间统计摘要：")
print(df["响应时间毫秒"].describe())
print()

plt.figure(figsize=(8, 5))
df["响应时间毫秒"].hist(bins=8, color="orange", edgecolor="black")
plt.title("服务器响应时间分布")
plt.xlabel("响应时间（毫秒）")
plt.ylabel("次数")
plt.savefig("response_time_hist.png")
print("直方图已保存为response_time_hist.png")