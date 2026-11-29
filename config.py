"""
策略参数集中管理配置文件
所有策略相关参数统一在此定义，方便调整和回测
"""

import os

# ========================
# 持仓管理
# ========================
MAX_POSITIONS = 5              # 最大持仓数量
MAX_POSITION_RATIO = 0.80      # 最大仓位比例（占总资产）
SINGLE_POSITION_RATIO = 0.20   # 单只股票最大仓位比例

# ========================
# 止损止盈
# ========================
STOP_LOSS_RATIO = 0.92         # 固定止损线（买入价 * 0.92 = -8%）
TAKE_PROFIT_RATIO = 1.20       # 固定止盈线（买入价 * 1.20 = +20%）
ATR_STOP_MULTIPLIER = 2        # ATR 止损倍数（价格 - 2*ATR）
ATR_PROFIT_MULTIPLIER = 3      # ATR 止盈倍数（价格 + 3*ATR）

# ========================
# 涨幅筛选
# ========================
MIN_CHANGE_PCT = 0             # 最低涨幅（%），0 表示不跌即可
MAX_CHANGE_PCT = 6             # 最高涨幅（%），超过视为追高风险大
GOOD_CHANGE_LOW = 1            # 温和涨幅区间下限（%）
GOOD_CHANGE_HIGH = 4           # 温和涨幅区间上限（%）

# ========================
# 熔断 (circuit_breaker.py)
# ========================
CIRCUIT_BREAKER_DAILY_LOSS_PCT = 8.0   # 单日亏损达到该百分比触发熔断
CIRCUIT_BREAKER_CONSECUTIVE_STOPS = 3  # 连续N次止损后触发熔断
CIRCUIT_BREAKER_COOLDOWN_MINUTES = 60  # 熔断后的冷却时长（分钟）
CIRCUIT_BREAKER_FILE = "circuit_breaker_state.json"

# ========================
# 运行周期
# ========================
SCAN_INTERVAL_MINUTES = 10     # 虚拟盘扫描间隔（分钟）

# ========================
# 日志
# ========================
LOG_MAX_BYTES = 10 * 1024 * 1024   # 日志文件最大 10MB
LOG_BACKUP_COUNT = 5                # 保留 5 个备份

# ========================
# 文件路径
# ========================
PORTFOLIO_FILE = "portfolio.json"


def history_dir() -> str:
    """历史目录。默认模块目录下的 history/, 可用环境变量覆盖。

    容器里只有 /app/history 是挂载卷, 写死的 <module>/history 会落在
    镜像层, 容器一删就没了 —— 统一从这里取。
    """
    import os
    return (os.environ.get("DVPACK_HISTORY_DIR")
            or os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "history"))

NET_VALUE_HISTORY_FILE = "net_value_history.json"

# ========================
# API Key
# ========================
API_KEY = os.getenv("OPENAI_API_KEY") or os.getenv("DASHSCOPE_API_KEY") or ""
API_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")

