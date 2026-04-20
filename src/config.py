import os

# --- 路径配置 ---
# 获取当前文件的父目录的父目录作为项目根目录
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
RESULTS_DIR = os.path.join(BASE_DIR, "results")

FILE_RAW_PRICE = os.path.join(DATA_RAW_DIR, "附件2.csv")
FILE_RAW_MACRO = os.path.join(DATA_RAW_DIR, "附件3.csv")

OUT_FACTOR = os.path.join(RESULTS_DIR, "合成因子序列.csv")
OUT_EQ_NAV = os.path.join(RESULTS_DIR, "等权组合净值序列.csv")
OUT_OPT_NAV = os.path.join(RESULTS_DIR, "优化后组合净值序列.csv")
OUT_PLOT = os.path.join(RESULTS_DIR, "backtest_comparison.png")

# --- 策略核心参数配置 ---
START_DATE = '2021-01-04'
HEDGE_POOL = ['518880.SH', '513500.SH', '159941.SZ', '512400.SH', '159985.SZ']
COMMISSION_RATE = 0.00025  # 万分之 2.5
VIX_EXTREME_THRESHOLD = 30 # 市场恐慌极值
MAX_WEIGHT_LIMIT = 0.35    # 单只标的权重严格封顶 35%