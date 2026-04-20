import pandas as pd
from src import config

def generate_factors(prices, macro):
    """计算底层因子并基于 VIX 动态合成综合因子"""
    print("🧠 [Phase 1] 正在执行宏观动态因子合成...")

    # 统一采样为周五数据（作为 T-1 信号基准，供下周一调仓使用）
    weekly_prices = prices.resample('W-FRI').last()
    vix_weekly = macro['市场恐慌程度：VIX指数'].resample('W-FRI').last().ffill()

    # 基础因子构建
    # 因子A：4周动量 (寻找强势标的)
    factor_mom = weekly_prices.pct_change(4) 
    # 因子B：4周低波 (标准差负数，寻找抗跌标的)
    factor_vol = -prices.pct_change().resample('W-FRI').std().rolling(4).mean() 

    # 横截面 Z-Score 标准化 (消除量纲差异)
    z_mom = factor_mom.apply(lambda x: (x - x.mean()) / x.std(), axis=1)
    z_vol = factor_vol.apply(lambda x: (x - x.mean()) / x.std(), axis=1)

    # VIX 动态权重合成
    vix_rank = vix_weekly.rolling(52).rank(pct=True) # 计算 VIX 在过去一年的百分位
    synthetic_factor = pd.DataFrame(index=z_mom.index, columns=z_mom.columns)

    for date in z_mom.index:
        if date not in vix_rank.index or pd.isna(vix_rank.loc[date]):
            w_mom, w_vol = 0.5, 0.5 
        else:
            current_vix_level = vix_rank.loc[date]
            w_vol = 0.3 + (current_vix_level * 0.4) # VIX 越高，低波防御权重越重
            w_mom = 1.0 - w_vol
        
        synthetic_factor.loc[date] = z_mom.loc[date] * w_mom + z_vol.loc[date] * w_vol
    
    # 保存合成因子
    synthetic_factor.to_csv(config.OUT_FACTOR)
    print(f"✅ 合成因子序列已生成: {config.OUT_FACTOR}")
    
    return synthetic_factor