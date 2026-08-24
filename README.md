# 服务器日志分析练习

## 项目简介
这是一个使用 Python 对模拟服务器访问日志进行基础分析的练习项目。
主要功能：
- 统计 HTTP 状态码分布
- 绘制状态码柱状图
- 分析响应时间（可选）

## 文件说明
- `server_log.csv`：模拟的服务器访问日志数据（20 行）
- `analyze_log.py`：日志分析脚本，统计状态码并生成柱状图
- `status_chart.png`：生成的状态码分布图

## 环境依赖
- Python 3.10
- pandas
- matplotlib
- numpy

安装命令：
```bash
pip install pandas matplotlib numpy