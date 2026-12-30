# 가상 포지션

!!! info "알림 기준 성적은 방식별 기록에 있습니다"
    이 페이지는 과거 **판정 기록**에서 매수 전환을 다시 만든 가상 포지션입니다. 알림이 나가지 않은 전환도 들어가서 건수가 [방식별 기록](../strategies/index.md)보다 많습니다. 실제로 알림이 나간 추천의 추천가·목표가·손절가와 「추천대로 했다면」 금액은 방식별 기록에서 보세요.

현재 **매수** 판정인 종목의 진입가 대비 현재 수익률·R-배수. 진입가 = 비매수→매수로 전환된 **첫 스냅샷 가격**, 현재가 = **최신 스냅샷 가격**입니다.

!!! warning "가정된 진입 (실제 체결 아님)"
    진입가는 판정이 매수로 바뀐 시점의 분석용 스냅샷 가격이며, 실제 매매 체결가가 아닙니다. R-배수·수익률은 그 가정 진입가 기준의 참고 수치입니다.

??? info "📘 R이 뭔가요? (수익률 %와 뭐가 다른가요)"
    **R = 이 매매에서 각오한 손실폭(진입가→손절가)을 1로 봤을 때, 지금 얼마나 벌었나**를 나타내는 숫자입니다.

    - **1R** = 진입가 − 손절가 (각오한 최대 손실폭)
    - **R배수** = 지금 이익 ÷ 1R

    예시: $100에 사서 손절을 $90에 뒀다면 1R = $10.
    현재가 $110이면 이익 $10 → **+1.0R** (각오한 손실만큼 벌었다는 뜻). 현재가가 $90까지 내려가 손절되면 **−1.0R**.

    **왜 수익률 %만으로는 부족한가?** 종목마다 손절폭이 다르기 때문입니다. +6% 올라도 손절이 −25% 멀리 있으면 +0.2R에 불과하고, +4%라도 손절이 −9%로 가까우면 +0.8R입니다. **R은 '감수한 위험 대비' 성과라, 종목이 달라도 같은 잣대로 비교**할 수 있습니다.

    | R 값 | 의미 |
    |------|------|
    | **+5R** | 목표 도달 (5:1 리워드) |
    | **+1.5R** | 손절선을 본전으로 올릴 때 |
    | **+1R** | 각오한 위험만큼 벌었다 |
    | **0R** | 본전 |
    | **−1R** | 손절 도달 (청산) |

<div class="seed-panel">
<label>시드 (원): <input type="number" id="seed-input" min="0" step="100000" placeholder="예: 10000000"></label>
&nbsp;&nbsp;<label>트레이드당 리스크: <input type="number" id="risk-input" min="0.1" step="0.1" value="1" style="width:4.5em"> %</label>
<p class="seed-hint">💡 시드를 입력하면 종목별 <b>주수·손익(원)</b>과 아래 <b>포트폴리오 요약</b>이 계산됩니다. 시드는 이 브라우저에만 저장되며 서버·공개 저장소에 올라가지 않습니다.</p>
<div id="seed-summary"></div>
</div>


| 종목 | 판정 | 진입일 | 진입가 | 현재가 | 수익률 | R | 손절까지 | 타겟까지 | 보유 | 주수 | 손익(원) |
|------|------|--------|--------|--------|--------|---|---------|---------|------|------|---------|
| [**ADP**](../snapshots/ADP-2026-12-31.md) Automatic Data Processing | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $260.26 | $321.51 | 🟢 +23.5% | +5.1R | -22.8% | -0.6% | 86일 | <span class="js-shares" data-ticker="ADP">—</span> | <span class="js-pnl" data-ticker="ADP">—</span> |
| [**LH**](../snapshots/LH-2026-12-31.md) Labcorp | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $308.65 | $381.85 | 🟢 +23.7% | +5.1R | -22.9% | -0.3% | 86일 | <span class="js-shares" data-ticker="LH">—</span> | <span class="js-pnl" data-ticker="LH">—</span> |
| [**KO**](../snapshots/KO-2026-12-31.md) Coca-Cola | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 06-30 | $82.65 | $94.07 | 🟢 +13.8% | +3.7R | -15.4% | +4.2% | 관측 184일 | <span class="js-shares" data-ticker="KO">—</span> | <span class="js-pnl" data-ticker="KO">—</span> |
| [**SKWD**](../snapshots/SKWD-2026-12-31.md) Skyward Specialty Insurance | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-02 | $55.01 | $64.56 | 🟢 +17.4% | +3.0R | -19.7% | +9.9% | 89일 | <span class="js-shares" data-ticker="SKWD">—</span> | <span class="js-pnl" data-ticker="SKWD">—</span> |
| [**XLV**](../snapshots/XLV-2026-12-31.md) 헬스케어 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 09-11 | $165.36 | $180.69 | 🟢 +9.3% | +3.0R | -11.3% | +5.7% | 110일 | <span class="js-shares" data-ticker="XLV">—</span> | <span class="js-pnl" data-ticker="XLV">—</span> |
| [**BR**](../snapshots/BR-2026-12-31.md) Broadridge Financial Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-04 | $180.62 | $197.00 | 🟢 +9.1% | +1.7R | -13.1% | +15.7% | 26일 | <span class="js-shares" data-ticker="BR">—</span> | <span class="js-pnl" data-ticker="BR">—</span> |
| [**SJM**](../snapshots/SJM-2026-12-31.md) J M Smucker | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-08 | $119.45 | $128.15 | 🟢 +7.3% | +1.5R | -11.3% | +15.9% | 83일 | <span class="js-shares" data-ticker="SJM">—</span> | <span class="js-pnl" data-ticker="SJM">—</span> |
| [**HUM**](../snapshots/HUM-2026-12-31.md) Humana | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $404.07 | $442.50 | 🟢 +9.5% | +1.4R | -15.0% | +22.8% | 86일 | <span class="js-shares" data-ticker="HUM">—</span> | <span class="js-pnl" data-ticker="HUM">—</span> |
| [**AAPL**](../snapshots/AAPL-2026-12-31.md) Apple | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 07-13 | $318.73 | $339.98 | 🟢 +6.7% | +1.4R | -10.9% | +16.8% | 관측 171일 | <span class="js-shares" data-ticker="AAPL">—</span> | <span class="js-pnl" data-ticker="AAPL">—</span> |
| [**ICE**](../snapshots/ICE-2026-12-31.md) Intercontinental Exchange | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-09 | $174.05 | $180.96 | 🟢 +4.0% | +0.9R | -8.2% | +18.3% | 51일 | <span class="js-shares" data-ticker="ICE">—</span> | <span class="js-pnl" data-ticker="ICE">—</span> |
| [**OMC**](../snapshots/OMC-2026-12-31.md) Omnicom Group | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-04 | $87.51 | $91.57 | 🟢 +4.6% | +0.8R | -9.9% | +22.8% | 56일 | <span class="js-shares" data-ticker="OMC">—</span> | <span class="js-pnl" data-ticker="OMC">—</span> |
| [**RTX**](../snapshots/RTX-2026-12-31.md) RTX | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $203.16 | $209.28 | 🟢 +3.0% | +0.7R | -7.3% | +19.0% | 23일 | <span class="js-shares" data-ticker="RTX">—</span> | <span class="js-pnl" data-ticker="RTX">—</span> |
| [**REGN**](../snapshots/REGN-2026-12-31.md) Regeneron Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-15 | $1,010.46 | $1,038.25 | 🟢 +2.8% | +0.5R | -8.0% | +24.0% | 15일 | <span class="js-shares" data-ticker="REGN">—</span> | <span class="js-pnl" data-ticker="REGN">—</span> |
| [**XLE**](../snapshots/XLE-2026-12-31.md) 에너지 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-22 | $61.44 | $62.67 | 🟢 +2.0% | +0.5R | -6.3% | +19.5% | 8일 | <span class="js-shares" data-ticker="XLE">—</span> | <span class="js-pnl" data-ticker="XLE">—</span> |
| [**NSC**](../snapshots/NSC-2026-12-31.md) Norfolk Southern | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-23 | $329.99 | $331.48 | 🟢 +0.5% | +0.1R | -4.6% | +20.3% | 7일 | <span class="js-shares" data-ticker="NSC">—</span> | <span class="js-pnl" data-ticker="NSC">—</span> |
| [**ZBRA**](../snapshots/ZBRA-2026-12-31.md) Zebra Technologies | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-17 | $323.18 | $325.77 | 🟢 +0.8% | +0.1R | -8.2% | +36.3% | 13일 | <span class="js-shares" data-ticker="ZBRA">—</span> | <span class="js-pnl" data-ticker="ZBRA">—</span> |
| [**DLTR**](../snapshots/DLTR-2026-12-31.md) Dollar Tree | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $150.17 | $149.38 | 🔴 -0.5% | -0.1R | -7.0% | +38.4% | 23일 | <span class="js-shares" data-ticker="DLTR">—</span> | <span class="js-pnl" data-ticker="DLTR">—</span> |
| [**PYPL**](../snapshots/PYPL-2026-12-31.md) PayPal | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-29 | $56.95 | $55.84 | 🔴 -1.9% | -0.4R | -3.2% | +27.8% | 62일 | <span class="js-shares" data-ticker="PYPL">—</span> | <span class="js-pnl" data-ticker="PYPL">—</span> |
| [**ALLE**](../snapshots/ALLE-2026-12-31.md) Allegion | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-17 | $186.75 | $182.40 | 🔴 -2.3% | -0.5R | -2.4% | +26.5% | 43일 | <span class="js-shares" data-ticker="ALLE">—</span> | <span class="js-pnl" data-ticker="ALLE">—</span> |
| [**DOCU**](../snapshots/DOCU-2026-12-31.md) DocuSign | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-23 | $85.27 | $82.49 | 🔴 -3.3% | -0.5R | -3.4% | +37.2% | 68일 | <span class="js-shares" data-ticker="DOCU">—</span> | <span class="js-pnl" data-ticker="DOCU">—</span> |
| [**PSX**](../snapshots/PSX-2026-12-31.md) Phillips 66 | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $269.72 | $260.10 | 🔴 -3.6% | -0.6R | -2.8% | +36.0% | 86일 | <span class="js-shares" data-ticker="PSX">—</span> | <span class="js-pnl" data-ticker="PSX">—</span> |
| [**SWKS**](../snapshots/SWKS-2026-12-31.md) Skyworks Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $83.91 | $77.56 | 🔴 -7.6% | -0.7R | -2.9% | +63.6% | 86일 | <span class="js-shares" data-ticker="SWKS">—</span> | <span class="js-pnl" data-ticker="SWKS">—</span> |
| [**PSA**](../snapshots/PSA-2026-12-31.md) Public Storage | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-02 | $333.24 | $321.86 | 🔴 -3.4% | -0.8R | -0.7% | +24.5% | 58일 | <span class="js-shares" data-ticker="PSA">—</span> | <span class="js-pnl" data-ticker="PSA">—</span> |
| [**NDSN**](../snapshots/NDSN-2026-12-31.md) Nordson | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $334.43 | $322.94 | 🔴 -3.4% | -0.9R | -0.3% | +22.7% | 86일 | <span class="js-shares" data-ticker="NDSN">—</span> | <span class="js-pnl" data-ticker="NDSN">—</span> |
| [**LLY**](../snapshots/LLY-2026-12-31.md) Eli Lilly | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-16 | $1,431.67 | $1,339.37 | 🔴 -6.4% | -1.1R | +0.4% | +39.1% | 44일 | <span class="js-shares" data-ticker="LLY">—</span> | <span class="js-pnl" data-ticker="LLY">—</span> |
| [**BBY**](../snapshots/BBY-2026-12-31.md) Best Buy | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $104.10 | $94.09 | 🔴 -9.6% | -1.3R | +2.7% | +50.5% | 50일 | <span class="js-shares" data-ticker="BBY">—</span> | <span class="js-pnl" data-ticker="BBY">—</span> |

**합계** 26포지션 · 평균 +0.9R · 양의 R 16/26

<script type="application/json" id="pos-data">
[{"ticker": "ADP", "entry": 260.260009765625, "stop": 248.3662021038046, "current": 321.510009765625, "r": 5.149738564935344}, {"ticker": "LH", "entry": 308.6499938964844, "stop": 294.24045744138505, "current": 381.8500061035156, "r": 5.079969951505748}, {"ticker": "KO", "entry": 82.6500015258789, "stop": 79.58074854770946, "current": 94.06999969482422, "r": 3.7207744849225155}, {"ticker": "SKWD", "entry": 55.0099983215332, "stop": 51.816288771641226, "current": 64.55999755859375, "r": 2.9902528980393854}, {"ticker": "XLV", "entry": 165.36000061035156, "stop": 160.2250376804351, "current": 180.69000244140625, "r": 2.985416261087607}, {"ticker": "BR", "entry": 180.6199951171875, "stop": 171.1653762959205, "current": 197.0, "r": 1.7324870724526422}, {"ticker": "SJM", "entry": 119.44999694824219, "stop": 113.63428139942769, "current": 128.14999389648438, "r": 1.4959460921391932}, {"ticker": "HUM", "entry": 404.07000732421875, "stop": 376.2195775037673, "current": 442.5, "r": 1.379870720973969}, {"ticker": "AAPL", "entry": 318.7300109863281, "stop": 303.02416303776556, "current": 339.9800109863281, "r": 1.3529992184818553}, {"ticker": "ICE", "entry": 174.0500030517578, "stop": 166.04758127805644, "current": 180.9550018310547, "r": 0.8628636398532511}, {"ticker": "OMC", "entry": 87.51000213623047, "stop": 82.52298586621299, "current": 91.56999969482422, "r": 0.8141135578407731}, {"ticker": "RTX", "entry": 203.16000366210938, "stop": 193.9815594859226, "current": 209.27999877929688, "r": 0.6667791403106916}, {"ticker": "REGN", "entry": 1010.4600219726562, "stop": 955.0830802562684, "current": 1038.25, "r": 0.5018330223014067}, {"ticker": "XLE", "entry": 61.435001373291016, "stop": 58.73803212344134, "current": 62.66999816894531, "r": 0.45792023610322397}, {"ticker": "NSC", "entry": 329.989990234375, "stop": 316.23726617391543, "current": 331.4849853515625, "r": 0.10870538161132437}, {"ticker": "ZBRA", "entry": 323.17999267578125, "stop": 299.00830993316214, "current": 325.7699890136719, "r": 0.10715002201001034}, {"ticker": "DLTR", "entry": 150.1699981689453, "stop": 138.8612122009374, "current": 149.3800048828125, "r": -0.06985659542657098}, {"ticker": "PYPL", "entry": 56.95000076293945, "stop": 54.0682841670979, "current": 55.84000015258789, "r": -0.38518729147527675}, {"ticker": "ALLE", "entry": 186.75, "stop": 177.97017673221018, "current": 182.39999389648438, "r": -0.49545485949293694}, {"ticker": "DOCU", "entry": 85.2699966430664, "stop": 79.68353783727808, "current": 82.48999786376953, "r": -0.49763166183493934}, {"ticker": "PSX", "entry": 269.7200012207031, "stop": 252.91199946436447, "current": 260.0950012207031, "r": -0.5726439192196185}, {"ticker": "SWKS", "entry": 83.91000366210938, "stop": 75.31621799170047, "current": 77.55999755859375, "r": -0.7389067341277411}, {"ticker": "PSA", "entry": 333.239990234375, "stop": 319.71498797053954, "current": 321.8599853515625, "r": -0.8414050261005519}, {"ticker": "NDSN", "entry": 334.42999267578125, "stop": 322.0358625562242, "current": 322.94000244140625, "r": -0.9270509606999038}, {"ticker": "LLY", "entry": 1431.6700439453125, "stop": 1345.3723470477985, "current": 1339.3699951171875, "r": -1.0695540222555335}, {"ticker": "BBY", "entry": 104.09500122070312, "stop": 96.58620672795256, "current": 94.08999633789062, "r": -1.3324382352549295}]
</script>

!!! warning "투자 유의 / Disclaimer"
    자동 규칙이 낸 신호를 기록한 개인 사이트입니다. **투자 자문이 아니며**, 매매 판단과 책임은 본인에게 있습니다.
    수치는 yfinance 기준이며 늦거나 틀릴 수 있습니다.

