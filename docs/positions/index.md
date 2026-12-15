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
| [**LH**](../snapshots/LH-2026-12-16.md) Labcorp | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $308.65 | $374.19 | 🟢 +21.2% | +4.5R | -21.4% | +1.7% | 71일 | <span class="js-shares" data-ticker="LH">—</span> | <span class="js-pnl" data-ticker="LH">—</span> |
| [**KO**](../snapshots/KO-2026-12-16.md) Coca-Cola | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 06-30 | $82.65 | $93.36 | 🟢 +13.0% | +3.5R | -14.8% | +5.0% | 관측 169일 | <span class="js-shares" data-ticker="KO">—</span> | <span class="js-pnl" data-ticker="KO">—</span> |
| [**ADP**](../snapshots/ADP-2026-12-16.md) Automatic Data Processing | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $260.26 | $300.71 | 🟢 +15.5% | +3.4R | -17.4% | +6.3% | 71일 | <span class="js-shares" data-ticker="ADP">—</span> | <span class="js-pnl" data-ticker="ADP">—</span> |
| [**XLV**](../snapshots/XLV-2026-12-16.md) 헬스케어 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 09-11 | $165.36 | $175.89 | 🟢 +6.4% | +2.1R | -8.9% | +8.6% | 95일 | <span class="js-shares" data-ticker="XLV">—</span> | <span class="js-pnl" data-ticker="XLV">—</span> |
| [**SKWD**](../snapshots/SKWD-2026-12-16.md) Skyward Specialty Insurance | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-02 | $55.01 | $59.87 | 🟢 +8.8% | +1.5R | -13.5% | +18.6% | 74일 | <span class="js-shares" data-ticker="SKWD">—</span> | <span class="js-pnl" data-ticker="SKWD">—</span> |
| [**SJM**](../snapshots/SJM-2026-12-16.md) J M Smucker | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-08 | $119.45 | $125.44 | 🟢 +5.0% | +1.0R | -9.4% | +18.4% | 68일 | <span class="js-shares" data-ticker="SJM">—</span> | <span class="js-pnl" data-ticker="SJM">—</span> |
| [**BR**](../snapshots/BR-2026-12-16.md) Broadridge Financial Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-04 | $180.62 | $190.34 | 🟢 +5.4% | +1.0R | -10.1% | +19.7% | 11일 | <span class="js-shares" data-ticker="BR">—</span> | <span class="js-pnl" data-ticker="BR">—</span> |
| [**CSCO**](../snapshots/CSCO-2026-12-16.md) Cisco Systems | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $110.64 | $118.44 | 🟢 +7.0% | +1.0R | -13.2% | +26.6% | 8일 | <span class="js-shares" data-ticker="CSCO">—</span> | <span class="js-pnl" data-ticker="CSCO">—</span> |
| [**PLTR**](../snapshots/PLTR-2026-12-16.md) Palantir | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-24 | $161.18 | $177.96 | 🟢 +10.4% | +0.9R | -19.7% | +41.7% | 21일 | <span class="js-shares" data-ticker="PLTR">—</span> | <span class="js-pnl" data-ticker="PLTR">—</span> |
| [**AAPL**](../snapshots/AAPL-2026-12-16.md) Apple | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 07-13 | $318.73 | $327.68 | 🟢 +2.8% | +0.6R | -7.5% | +21.2% | 관측 156일 | <span class="js-shares" data-ticker="AAPL">—</span> | <span class="js-pnl" data-ticker="AAPL">—</span> |
| [**HUM**](../snapshots/HUM-2026-12-16.md) Humana | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $404.07 | $417.24 | 🟢 +3.3% | +0.5R | -9.8% | +30.2% | 71일 | <span class="js-shares" data-ticker="HUM">—</span> | <span class="js-pnl" data-ticker="HUM">—</span> |
| [**ICE**](../snapshots/ICE-2026-12-16.md) Intercontinental Exchange | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-09 | $174.05 | $175.51 | 🟢 +0.8% | +0.2R | -5.4% | +22.0% | 36일 | <span class="js-shares" data-ticker="ICE">—</span> | <span class="js-pnl" data-ticker="ICE">—</span> |
| [**OMC**](../snapshots/OMC-2026-12-16.md) Omnicom Group | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-04 | $87.51 | $87.66 | 🟢 +0.2% | +0.0R | -5.9% | +28.3% | 41일 | <span class="js-shares" data-ticker="OMC">—</span> | <span class="js-pnl" data-ticker="OMC">—</span> |
| [**REGN**](../snapshots/REGN-2026-12-16.md) Regeneron Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-15 | $1,010.46 | $1,010.46 | ⚪ +0.0% | +0.0R | -5.5% | +27.4% | 0일 | <span class="js-shares" data-ticker="REGN">—</span> | <span class="js-pnl" data-ticker="REGN">—</span> |
| [**GEN**](../snapshots/GEN-2026-12-16.md) Gen Digital | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-11 | $31.32 | $30.64 | 🔴 -2.2% | -0.3R | -5.0% | +38.3% | 4일 | <span class="js-shares" data-ticker="GEN">—</span> | <span class="js-pnl" data-ticker="GEN">—</span> |
| [**RTX**](../snapshots/RTX-2026-12-16.md) RTX | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $203.16 | $199.62 | 🔴 -1.7% | -0.4R | -2.8% | +24.8% | 8일 | <span class="js-shares" data-ticker="RTX">—</span> | <span class="js-pnl" data-ticker="RTX">—</span> |
| [**VRTX**](../snapshots/VRTX-2026-12-16.md) Vertex Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-23 | $538.54 | $519.85 | 🔴 -3.5% | -0.6R | -2.4% | +33.7% | 22일 | <span class="js-shares" data-ticker="VRTX">—</span> | <span class="js-pnl" data-ticker="VRTX">—</span> |
| [**DLTR**](../snapshots/DLTR-2026-12-16.md) Dollar Tree | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $150.17 | $142.38 | 🔴 -5.2% | -0.7R | -2.5% | +45.2% | 8일 | <span class="js-shares" data-ticker="DLTR">—</span> | <span class="js-pnl" data-ticker="DLTR">—</span> |
| [**SWKS**](../snapshots/SWKS-2026-12-16.md) Skyworks Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $83.91 | $76.43 | 🔴 -8.9% | -0.9R | -1.5% | +66.0% | 71일 | <span class="js-shares" data-ticker="SWKS">—</span> | <span class="js-pnl" data-ticker="SWKS">—</span> |
| [**ALLE**](../snapshots/ALLE-2026-12-16.md) Allegion | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-17 | $186.75 | $178.91 | 🔴 -4.2% | -0.9R | -0.5% | +28.9% | 28일 | <span class="js-shares" data-ticker="ALLE">—</span> | <span class="js-pnl" data-ticker="ALLE">—</span> |
| [**LLY**](../snapshots/LLY-2026-12-16.md) Eli Lilly | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-16 | $1,431.67 | $1,347.17 | 🔴 -5.9% | -1.0R | -0.1% | +38.3% | 29일 | <span class="js-shares" data-ticker="LLY">—</span> | <span class="js-pnl" data-ticker="LLY">—</span> |
| [**ED**](../snapshots/ED-2026-12-16.md) Consolidated Edison | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $119.28 | $114.49 | 🔴 -4.0% | -1.1R | +0.3% | +23.5% | 35일 | <span class="js-shares" data-ticker="ED">—</span> | <span class="js-pnl" data-ticker="ED">—</span> |
| [**DOCU**](../snapshots/DOCU-2026-12-16.md) DocuSign | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-23 | $85.27 | $79.08 | 🔴 -7.3% | -1.1R | +0.8% | +43.1% | 53일 | <span class="js-shares" data-ticker="DOCU">—</span> | <span class="js-pnl" data-ticker="DOCU">—</span> |
| [**PSA**](../snapshots/PSA-2026-12-16.md) Public Storage | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-02 | $333.24 | $317.90 | 🔴 -4.6% | -1.1R | +0.6% | +26.1% | 43일 | <span class="js-shares" data-ticker="PSA">—</span> | <span class="js-pnl" data-ticker="PSA">—</span> |
| [**NDSN**](../snapshots/NDSN-2026-12-16.md) Nordson | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $334.43 | $319.09 | 🔴 -4.6% | -1.2R | +0.9% | +24.2% | 71일 | <span class="js-shares" data-ticker="NDSN">—</span> | <span class="js-pnl" data-ticker="NDSN">—</span> |
| [**PYPL**](../snapshots/PYPL-2026-12-16.md) PayPal | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-29 | $56.95 | $53.05 | 🔴 -6.8% | -1.4R | +1.9% | +34.5% | 47일 | <span class="js-shares" data-ticker="PYPL">—</span> | <span class="js-pnl" data-ticker="PYPL">—</span> |
| [**BBY**](../snapshots/BBY-2026-12-16.md) Best Buy | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $104.10 | $90.97 | 🔴 -12.6% | -1.7R | +6.2% | +55.7% | 35일 | <span class="js-shares" data-ticker="BBY">—</span> | <span class="js-pnl" data-ticker="BBY">—</span> |
| [**PSX**](../snapshots/PSX-2026-12-16.md) Phillips 66 | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $269.72 | $229.96 | 🔴 -14.7% | -2.4R | +10.0% | +53.8% | 71일 | <span class="js-shares" data-ticker="PSX">—</span> | <span class="js-pnl" data-ticker="PSX">—</span> |

**합계** 28포지션 · 평균 +0.2R · 양의 R 13/28

<script type="application/json" id="pos-data">
[{"ticker": "LH", "entry": 308.6499938964844, "stop": 294.24045744138505, "current": 374.19000244140625, "r": 4.548377302014334}, {"ticker": "KO", "entry": 82.6500015258789, "stop": 79.58074854770946, "current": 93.36000061035156, "r": 3.489448136288943}, {"ticker": "ADP", "entry": 260.260009765625, "stop": 248.3662021038046, "current": 300.7099914550781, "r": 3.400927847462943}, {"ticker": "XLV", "entry": 165.36000061035156, "stop": 160.2250376804351, "current": 175.88999938964844, "r": 2.0506474775014913}, {"ticker": "SKWD", "entry": 55.0099983215332, "stop": 51.816288771641226, "current": 59.869998931884766, "r": 1.521741578070537}, {"ticker": "SJM", "entry": 119.44999694824219, "stop": 113.63428139942769, "current": 125.44000244140625, "r": 1.0299687876559052}, {"ticker": "BR", "entry": 180.6199951171875, "stop": 171.1653762959205, "current": 190.33999633789062, "r": 1.0280690744336716}, {"ticker": "CSCO", "entry": 110.63999938964844, "stop": 102.78272363177024, "current": 118.44000244140625, "r": 0.9927108697867755}, {"ticker": "PLTR", "entry": 161.17999267578125, "stop": 142.97678821615244, "current": 177.9600067138672, "r": 0.9218164897999563}, {"ticker": "AAPL", "entry": 318.7300109863281, "stop": 303.02416303776556, "current": 327.67999267578125, "r": 0.5698502697062114}, {"ticker": "HUM", "entry": 404.07000732421875, "stop": 376.2195775037673, "current": 417.239990234375, "r": 0.4728825729104231}, {"ticker": "ICE", "entry": 174.0500030517578, "stop": 166.04758127805644, "current": 175.50999450683594, "r": 0.18244370221476505}, {"ticker": "OMC", "entry": 87.51000213623047, "stop": 82.52298586621299, "current": 87.66000366210938, "r": 0.03007841116956704}, {"ticker": "REGN", "entry": 1010.4600219726562, "stop": 955.0830802562684, "current": 1010.4600219726562, "r": 0.0}, {"ticker": "GEN", "entry": 31.31999969482422, "stop": 29.110954858905366, "current": 30.639999389648438, "r": -0.3078254882467947}, {"ticker": "RTX", "entry": 203.16000366210938, "stop": 193.9815594859226, "current": 199.6199951171875, "r": -0.385687212012067}, {"ticker": "VRTX", "entry": 538.5399780273438, "stop": 507.2052884557284, "current": 519.8499755859375, "r": -0.5964636221683417}, {"ticker": "DLTR", "entry": 150.1699981689453, "stop": 138.8612122009374, "current": 142.3800048828125, "r": -0.6888443470563836}, {"ticker": "SWKS", "entry": 83.91000366210938, "stop": 75.31621799170047, "current": 76.43000030517578, "r": -0.8703967778355919}, {"ticker": "ALLE", "entry": 186.75, "stop": 177.97017673221018, "current": 178.91000366210938, "r": -0.8929560537571295}, {"ticker": "LLY", "entry": 1431.6700439453125, "stop": 1345.3723470477985, "current": 1347.1700439453125, "r": -0.9791686573090249}, {"ticker": "ED", "entry": 119.27999877929688, "stop": 114.85268919586858, "current": 114.48999786376953, "r": -1.0819213848194904}, {"ticker": "DOCU", "entry": 85.2699966430664, "stop": 79.68353783727808, "current": 79.08000183105469, "r": -1.1080355243285869}, {"ticker": "PSA", "entry": 333.239990234375, "stop": 319.71498797053954, "current": 317.8999938964844, "r": -1.1341954728472232}, {"ticker": "NDSN", "entry": 334.42999267578125, "stop": 322.0358625562242, "current": 319.0899963378906, "r": -1.23768236979255}, {"ticker": "PYPL", "entry": 56.95000076293945, "stop": 54.0682841670979, "current": 53.04999923706055, "r": -1.3533605391684889}, {"ticker": "BBY", "entry": 104.09500122070312, "stop": 96.58620672795256, "current": 90.9749984741211, "r": -1.7472848350356178}, {"ticker": "PSX", "entry": 269.7200012207031, "stop": 252.91199946436447, "current": 229.9600067138672, "r": -2.3655396449397443}]
</script>

!!! warning "투자 유의 / Disclaimer"
    자동 규칙이 낸 신호를 기록한 개인 사이트입니다. **투자 자문이 아니며**, 매매 판단과 책임은 본인에게 있습니다.
    수치는 yfinance 기준이며 늦거나 틀릴 수 있습니다.

