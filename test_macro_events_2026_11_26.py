"""시장 현황 「주요 이벤트 뒤 등락」 칸 (sitegen/macro_events.py, 2026-11-26)."""
import json

from sitegen import macro_events as mev
from sitegen import market_page


def _row(n=50, d0=60.0):
    return {"n": n, "d0_up": d0, "d1_up": 52.0, "w1_up": 55.0, "range": 1.7}


DATA = {
    "start": "1994-01-01", "last_bar": "2026-11-25",
    "tables": {"SPY": {"fed_cut": _row(12, 71.0), "vix30": _row(85, 3.5), "cpi": _row(393),
                       "any": _row(8281, 53.7)},
               "NASDAQ": {"cpi": _row(393)}},
    "recent": [{"date": "2026-11-20", "kind": "vix30"}],
    "upcoming": [{"date": "2026-12-01", "kind": "fomc"}],
    "next": {"jobs": "2026-12-04", "fomc": "2026-12-09", "cpi": "2026-12-10"},
}


def _line(text, label):
    return next(l for l in text.splitlines() if f"| {label} " in l or f"**{label}**" in l)


def test_close_defined_event_hides_same_day_column():
    text = "\n".join(mev.section(DATA))
    assert "| 3%" not in _line(text, "VIX 30 돌파") and "| — |" in _line(text, "VIX 30 돌파")


def test_small_sample_is_marked_and_baseline_row_present():
    text = "\n".join(mev.section(DATA))
    assert "12 ⚠" in _line(text, "금리 인하")
    assert "아무 날 (비교)" in text and "54%" in text


def test_this_week_events_are_bold_and_fomc_bolds_fed_rows():
    text = "\n".join(mev.section(DATA))
    assert "**VIX 30 돌파**" in text
    assert "**금리 인하**" in text                       # 예정 FOMC
    assert "**CPI 발표**" not in text
    assert "다음 예정: 고용 12/04 · 금리 결정 12/09 · CPI 12/10" in text


def test_both_index_tabs_rendered():
    text = "\n".join(mev.section(DATA))
    assert '=== "SPY"' in text and '=== "나스닥"' in text


def test_market_page_includes_section_only_when_file_exists(tmp_path, monkeypatch):
    monkeypatch.setattr("sitegen.config.FEAR_INDEX_JSON", tmp_path / "none.json")
    monkeypatch.setattr("sitegen.config.MACRO_EVENTS_JSON", tmp_path / "macro.json")
    assert "주요 이벤트 뒤 등락" not in market_page._fear_index_page()
    (tmp_path / "macro.json").write_text(json.dumps(DATA, ensure_ascii=False), encoding="utf-8")
    assert "주요 이벤트 뒤 등락" in market_page._fear_index_page()
