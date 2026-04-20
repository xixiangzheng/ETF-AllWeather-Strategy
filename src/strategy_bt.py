import bt
import pandas as pd
import numpy as np
from src import config

class AllWeatherStrategy(bt.Algo):
    def __init__(self, synthetic_factor, macro, is_optimized=False):
        super(AllWeatherStrategy, self).__init__()
        self.synthetic_factor = synthetic_factor
        self.macro = macro
        self.is_optimized = is_optimized

    def __call__(self, target):
        t0 = target.now # T0: 当前调仓日 (每周一)
        
        # 【核心红线防护】：严格获取 T0 之前的最新因子，彻底杜绝未来函数
        valid_dates = self.synthetic_factor.index[self.synthetic_factor.index < t0]
        if len(valid_dates) == 0:
            return True
        t_minus_1 = valid_dates[-1] 
        
        current_factors = self.synthetic_factor.loc[t_minus_1].dropna()
        
        # 确保选出的标的在 T0 当天已上市且未停牌
        available_assets = [a for a in current_factors.index if a in target.universe.columns and not np.isnan(target.universe.loc[t0, a])]
        
        if len(available_assets) < 3: 
            return True
            
        # 截面优选 Top 6
        selected_assets = current_factors[available_assets].sort_values(ascending=False).head(6).index.tolist()
        
        equity_exposure = 1.0 
        
        if self.is_optimized:
            # 【优化约束 1】：全天候多资产强制对冲
            if not any(a in config.HEDGE_POOL for a in selected_assets):
                available_hedge = [a for a in config.HEDGE_POOL if a in available_assets]
                if available_hedge:
                    best_hedge = current_factors[available_hedge].idxmax()
                    selected_assets[-1] = best_hedge
            
            # 【优化约束 2】：VIX 极值风控降仓
            try:
                valid_macro = self.macro.index[self.macro.index < t0]
                vix = self.macro.loc[valid_macro[-1], '市场恐慌程度：VIX指数']
                if vix > config.VIX_EXTREME_THRESHOLD: 
                    equity_exposure = 0.5 
            except: pass
        
        # 计算持仓权重
        if self.is_optimized:
            # 【优化约束 3】：Risk Parity 风险平价配权
            hist_prices = target.universe.loc[:t0 - pd.Timedelta(days=1), selected_assets]
            if len(hist_prices) >= 20:
                vols = hist_prices.iloc[-20:].pct_change().std()
            else:
                vols = pd.Series(0.01, index=selected_assets)
            
            vols = vols.fillna(vols.mean()).replace(0, 0.01).fillna(0.01)
            inv_vols = 1.0 / vols
            weights = (inv_vols / inv_vols.sum()) * equity_exposure
        else:
            weights = pd.Series(1.0 / len(selected_assets), index=selected_assets)
            
        # 【硬约束】：单只标的权重严格封顶
        weights = weights.clip(upper=config.MAX_WEIGHT_LIMIT)
        
        target.temp['weights'] = weights.dropna().to_dict()
        return True

def run_backtest_engine(prices, macro, synthetic_factor):
    """构建回测模型并运行基准与优化策略"""
    print("⏳ [Phase 2&3] 正在执行 T-1 严谨回测 (摩擦成本: 万分之 2.5)...")
    
    def create_bt(name, is_opt):
        s = bt.Strategy(name, [
            bt.algos.RunWeekly(run_on_first_date=True), 
            bt.algos.SelectAll(),
            AllWeatherStrategy(synthetic_factor, macro, is_optimized=is_opt),
            bt.algos.Rebalance()
        ])
        return bt.Backtest(s, prices, commissions=lambda q, p: abs(q) * p * config.COMMISSION_RATE)

    bt_eq = create_bt('Task2_Equal', False)
    bt_opt = create_bt('Task3_Optimized', True)

    res = bt.run(bt_eq, bt_opt)
    return res