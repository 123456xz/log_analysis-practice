import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

#读取数据
df = pd.read_csv("server_log.csv")

#统计各状态码出现次数
status_counts = df["状态码"].value_counts()
print("状态码统计：")
print(status_counts)

#画柱状图
status_counts.plot(kind="bar", color="steelblue")
plt.title("服务器状态码分布")
plt.xlabel("状态码")
plt.ylabel("次数")
plt.savefig("status_chart.png")
plt.show()
print("图表已保存为status_chart.png")
