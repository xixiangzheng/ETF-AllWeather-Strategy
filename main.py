import os
import matplotlib.pyplot as plt
import warnings

# 导入拆分后的模块
from src import config
from src.data_processor import load_and_clean_data
from src.alpha_model import generate_factors
from src.strategy_bt import run_backtest_engine

warnings.filterwarnings("ignore")

def ensure_directories():
    """确保必需的数据和结果目录存在"""
    os.makedirs(config.DATA_RAW_DIR, exist_ok=True)
    os.makedirs(config.RESULTS_DIR, exist_ok=True)

if __name__ == "__main__":
    # 0. 初始化目录
    ensure_directories()
    
    # 1. 数据工程
    prices, macro = load_and_clean_data()
    
    # 2. 因子生成
    synthetic_factor = generate_factors(prices, macro)
    
    # 3. 运行回测引擎
    res = run_backtest_engine(prices, macro, synthetic_factor)
    
    # 4. 输出并保存结果
    res.prices['Task2_Equal'].to_csv(config.OUT_EQ_NAV, header=['净值'])
    res.prices['Task3_Optimized'].to_csv(config.OUT_OPT_NAV, header=['净值'])

    print(f"✅ 任务二等权净值已保存: {config.OUT_EQ_NAV}")
    print(f"✅ 任务三优化净值已保存: {config.OUT_OPT_NAV}")

    # 绘制对比图
    plt.figure(figsize=(10, 6))
    res.plot(title="Task 2 (Equal Weight) vs Task 3 (Optimized All-Weather) - 2021 to Present")
    plt.savefig(config.OUT_PLOT)
    print(f"✅ 净值对比图已保存: {config.OUT_PLOT}")

    print("\n🎉 策略运行大功告成！以下为核心绩效指标：")
    res.display()