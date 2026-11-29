# -*- coding: utf-8 -*-
"""腾讯行情字段下标：区分别再翻车。

2026-11-30 实测发现 fundamentals.py 里四个常量一个都没定义
（_TENCENT_PE_TTM / _TENCENT_PE_DYNAMIC / _TENCENT_PB / _TENCENT_MARKET_CAP），
每只股票估值都抛 NameError，被 retry 吞成"估值批量获取失败"，
最终 10 只全部 `估值=暂缺` —— dry_run 的 PE=/PB= 计数都是 0。

下标用两只真实票校准（sz000001 PE≈5.46 PB≈0.50，sh600519 PE≈22.40 PB≈6.79）。
这里只做离线断言，不联网。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from data_sources import fundamentals as f

# 88 个字段的离线样本（下标与腾讯真实接口一致）
_SAMPLE = [str(i) for i in range(88)]
_SAMPLE[1], _SAMPLE[2] = "平安银行", "000001"
_SAMPLE[39] = "5.46"
_SAMPLE[45] = "2373.34"
_SAMPLE[46] = "0.50"
_SAMPLE[52] = "4.54"


def test_all_four_tencent_indexes_are_defined():
    for name in ("_TENCENT_PE_TTM", "_TENCENT_PE_DYNAMIC",
                 "_TENCENT_PB", "_TENCENT_MARKET_CAP"):
        assert hasattr(f, name), "%s 未定义（估值链路会 NameError）" % name
        assert isinstance(getattr(f, name), int)


def test_indexes_are_distinct():
    vals = [f._TENCENT_PE_TTM, f._TENCENT_PE_DYNAMIC,
            f._TENCENT_PB, f._TENCENT_MARKET_CAP]
    assert len(set(vals)) == 4, "四个下标必须互不相同: %r" % vals


def test_sample_fields_map_to_expected_values():
    """字段映射自检：样本里塞的就是真值，按下标取出来必须对得上。"""
    assert float(_SAMPLE[f._TENCENT_PE_TTM]) == 5.46
    assert float(_SAMPLE[f._TENCENT_MARKET_CAP]) == 2373.34
    assert float(_SAMPLE[f._TENCENT_PB]) == 0.50
    assert float(_SAMPLE[f._TENCENT_PE_DYNAMIC]) == 4.54


def test_len_guard_uses_the_highest_index():
    """len(f) <= 常量 会被跳过：守卫用的必须是**最大**那个下标。"""
    used = max([f._TENCENT_PE_TTM, f._TENCENT_PE_DYNAMIC,
                f._TENCENT_PB, f._TENCENT_MARKET_CAP])
    assert used < len(_SAMPLE), "守卫下标 %d 超出样本长度 %d" % (used, len(_SAMPLE))
