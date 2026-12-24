"""시장 현황 「주요 이벤트 뒤 등락」 칸 (2026-11-26 사용자 요청).

재료 data/macro_events.json 은 core/macro_events.py 가 매일 스캔 뒤 만든다.
사이트는 core 를 불러오지 않으므로 여기서는 읽어 그리기만 한다.
"""
from __future__ import annotations

import json

from sitegen import config as cfg

# 표에 보이는 이름 (폰 폭에 맞춰 짧게). 저장 키는 core.macro_events.KINDS 와 같다.
ROW_LABELS = [
    ("fed_cut", "금리 인하"),
    ("fed_cut_rec", "금리 인하 (침체 중)"),
    ("fed_hike", "금리 인상"),
    ("fed_hold", "금리 동결"),
    ("cpi", "CPI 발표"),
    ("jobs", "고용보고서 발표"),
    ("vix30", "VIX 30 돌파"),
    ("nq200", "나스닥 200일선 이탈"),
]
# 그날 종가로 정한 이벤트: 당일 등락은 정의상 하락이라 칸을 비운다
CLOSE_DEFINED = {"vix30", "nq200"}
FED_KINDS = {"fed_cut", "fed_cut_rec", "fed_hike", "fed_hold"}
SMALL_SAMPLE = 20
_NEXT_LABELS = [("jobs", "고용"), ("fomc", "금리 결정"), ("cpi", "CPI")]
_LABEL = dict(ROW_LABELS)


def load() -> "dict | None":
    if not cfg.MACRO_EVENTS_JSON.exists():
        return None
    try:
        return json.loads(cfg.MACRO_EVENTS_JSON.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None


def _pct(v, digits: int = 0) -> str:
    return "—" if v is None else f"{v:.{digits}f}%"


def _md(s: str) -> str:
    return s[5:].replace("-", "/") if s and len(s) == 10 else s


def _highlight(data: dict) -> set:
    """이번 주에 일어났거나 일어날 이벤트의 줄."""
    keys = {e["kind"] for e in data.get("recent", [])}
    for e in data.get("upcoming", []):
        keys |= FED_KINDS if e["kind"] == "fomc" else {e["kind"]}
    return keys


def _table(rows: dict, hot: set, indent: str) -> list[str]:
    out = [f"{indent}| 이벤트 | 횟수 | 당일 | 다음 날 | 1주 | 흔들림 |",
           f"{indent}|---|---:|---:|---:|---:|---:|"]
    for key, label in ROW_LABELS:
        r = rows.get(key)
        if not r:
            continue
        name = f"**{label}**" if key in hot else label
        n = f"{r['n']} ⚠" if r["n"] < SMALL_SAMPLE else str(r["n"])
        d0 = "—" if key in CLOSE_DEFINED else _pct(r["d0_up"])
        out.append(f"{indent}| {name} | {n} | {d0} | {_pct(r['d1_up'])} | "
                   f"{_pct(r['w1_up'])} | {_pct(r['range'], 1)} |")
    a = rows.get("any")
    if a:
        out.append(f"{indent}| *아무 날 (비교)* | {a['n']} | {_pct(a['d0_up'])} | "
                   f"{_pct(a['d1_up'])} | {_pct(a['w1_up'])} | {_pct(a['range'], 1)} |")
    return out


def section(data: "dict | None") -> list[str]:
    if not data or not data.get("tables"):
        return []
    hot = _highlight(data)
    lines = ["## 주요 이벤트 뒤 등락", ""]

    now = []
    for e in data.get("recent", []):
        now.append(f"{_md(e['date'])} {_LABEL.get(e['kind'], e['kind'])} 있었음")
    nxt = data.get("next", {})
    soon = [f"{lab} {_md(nxt[k])}" for k, lab in _NEXT_LABELS if k in nxt]
    if now:
        lines += ["이번 주: " + " · ".join(now), ""]
    if soon:
        lines += ["다음 예정: " + " · ".join(soon), ""]

    for name, title in [("SPY", "SPY"), ("NASDAQ", "나스닥")]:
        rows = data["tables"].get(name)
        if not rows:
            continue
        lines += [f'=== "{title}"', "", *_table(rows, hot, "    "), ""]

    lines += [
        '<p class="m-fine">오른 비율(%) · 흔들림은 그날 고가와 저가 차이. '
        f'{data.get("start", "")[:4]}년부터 · 1주는 5거래일<br>'
        "당일은 발표 전날 종가 대비, 다음 날·1주는 당일 종가 대비<br>"
        "VIX·200일선은 그날 종가로 정해 당일 칸이 없다 · ⚠ 횟수 20 미만<br>"
        "굵은 줄은 이번 주 이벤트 · 매매 신호 아님 · "
        f'{data.get("last_bar", "")} 종가까지</p>', ""]
    return lines
