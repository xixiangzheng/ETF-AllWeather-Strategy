import bt

def run_backtest(name, strategy_obj, prices, commission):
    """
    封装 bt 引擎的执行流程。
    """
    s = bt.Strategy(name, [
        bt.algos.RunWeekly(run_on_first_date=True),  # 初始日即调仓
        bt.algos.SelectAll(),
        strategy_obj,
        bt.algos.Rebalance()
    ])
    
    test = bt.Backtest(s, prices, commissions=lambda q, p: abs(q) * p * commission)
    return bt.run(test)