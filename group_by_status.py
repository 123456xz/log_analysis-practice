import pandas as pd
import matplotlib.pyplot as plt

# 解决中文乱码（如果之前没设置过）
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 1. 读取数据
df = pd.read_csv("server_log.csv")

# 2. 先按状态码分组，计算平均响应时间
grouped = df.groupby("状态码")["响应时间毫秒"].agg(["mean", "max", "count"])
grouped.columns = ["平均响应时间", "最大响应时间", "请求数"]
print(grouped)

# 3. 再画图（此时 grouped 已经存在）
# 注意：颜色列表长度必须和状态码数量一致
colors = ["green", "green", "red", "red"]  # 假设只有4种状态码：200,301,404,500
plt.bar(grouped.index.astype(str), grouped["平均响应时间"], color=colors)
plt.xlabel("状态码")
plt.ylabel("平均响应时间 (ms)")
plt.title("各状态码平均响应时间")
plt.savefig("status_avg_response.png")
print("图表已保存为 status_avg_response.png")