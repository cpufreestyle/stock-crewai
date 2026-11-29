# -*- coding: utf-8 -*-
"""load_portfolio 的容错：读不出来要回默认持仓，不能把服务带崩。

来源是一个真实部署事故：docker compose 挂载一个**不存在**的
`./portfolio.json` 时，Docker 会把源建造成**目录**，随后
`load_portfolio()` 抛 `IsADirectoryError` —— 而这个函数在各入口
（web_dashboard / broker_trader / run_virtual_v4）的启动路径上，
结果就是容器起来就挂。
"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))

import portfolio_tracker as pt


def _use(monkeypatch, path):
    monkeypatch.setattr(pt, "PORTFOLIO_FILE", str(path))


def test_directory_path_falls_back_to_default(monkeypatch, tmp_path):
    """挂载源被 Docker 建成目录时，回默认持仓而不是抛 IsADirectoryError。"""
    d = tmp_path / "portfolio.json"
    d.mkdir()
    _use(monkeypatch, d)
    p = pt.load_portfolio()
    assert p["cash"] == 100000
    assert p["positions"] == {}


def test_half_written_json_falls_back_to_default(monkeypatch, tmp_path):
    """并发写留下的半截 JSON 同理。"""
    f = tmp_path / "portfolio.json"
    f.write_text('{"cash": 1, "posi', encoding="utf-8")
    _use(monkeypatch, f)
    p = pt.load_portfolio()
    assert p["cash"] == 100000


def test_missing_file_falls_back_to_default(monkeypatch, tmp_path):
    _use(monkeypatch, tmp_path / "nope.json")
    assert pt.load_portfolio()["cash"] == 100000


def test_a_readable_file_is_returned_untouched(monkeypatch, tmp_path):
    """正常文件必须原样返回 —— 兜底不许改掉正常路径的行为。"""
    f = tmp_path / "portfolio.json"
    payload = {"cash": 4242, "positions": {"600000": 100}}
    f.write_text(json.dumps(payload), encoding="utf-8")
    _use(monkeypatch, f)
    assert pt.load_portfolio() == payload
