import pandas as pd
from src import config

def load_and_clean_data():
    """读取并清洗量价与宏观数据，返回对齐后的 prices 和 macro"""
    print("🧹 [Phase 0] 正在读取并清洗原始附件数据...")
    
    try:
        # 1. 清洗 ETF 量价数据
        raw_prices = pd.read_csv(config.FILE_RAW_PRICE)
        prices_wide = raw_prices.pivot(index='date', columns='sec', values='close')
        prices_wide.index = pd.to_datetime(prices_wide.index)
        
        # 严格截断时间，并处理停牌/未上市数据 (前值填充 ffill)
        prices = prices_wide.loc[config.START_DATE:].ffill()
        
        # 2. 清洗高频宏观数据
        raw_macro = pd.read_csv(config.FILE_RAW_MACRO, index_col=0, parse_dates=True)
        
        # 提取并向交易日历对齐，防止节假日数据错位导致回测报错
        macro = raw_macro.loc[config.START_DATE:]
        macro = macro.reindex(prices.index).ffill()

        print(f"✅ 数据清洗完成！已构建宽表矩阵，时间起点: {config.START_DATE}")
        return prices, macro

    except FileNotFoundError as e:
        print(f"❌ 致命错误：未找到原始附件！请确保数据放在 data/raw/ 目录下。\n{e}")
        exit()
    except KeyError as e:
        print(f"❌ 字段错误：原始附件的列名不匹配，请检查 CSV 中的列名。\n{e}")
        exit()