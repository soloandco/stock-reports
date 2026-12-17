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
| [**LH**](../snapshots/LH-2026-12-18.md) Labcorp | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $308.65 | $381.88 | 🟢 +23.7% | +5.1R | -22.9% | -0.3% | 73일 | <span class="js-shares" data-ticker="LH">—</span> | <span class="js-pnl" data-ticker="LH">—</span> |
| [**ADP**](../snapshots/ADP-2026-12-18.md) Automatic Data Processing | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $260.26 | $306.51 | 🟢 +17.8% | +3.9R | -19.0% | +4.3% | 73일 | <span class="js-shares" data-ticker="ADP">—</span> | <span class="js-pnl" data-ticker="ADP">—</span> |
| [**KO**](../snapshots/KO-2026-12-18.md) Coca-Cola | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 06-30 | $82.65 | $92.81 | 🟢 +12.3% | +3.3R | -14.3% | +5.6% | 관측 171일 | <span class="js-shares" data-ticker="KO">—</span> | <span class="js-pnl" data-ticker="KO">—</span> |
| [**XLV**](../snapshots/XLV-2026-12-18.md) 헬스케어 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 09-11 | $165.36 | $177.80 | 🟢 +7.5% | +2.4R | -9.9% | +7.4% | 97일 | <span class="js-shares" data-ticker="XLV">—</span> | <span class="js-pnl" data-ticker="XLV">—</span> |
| [**SKWD**](../snapshots/SKWD-2026-12-18.md) Skyward Specialty Insurance | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-02 | $55.01 | $61.70 | 🟢 +12.2% | +2.1R | -16.0% | +15.0% | 76일 | <span class="js-shares" data-ticker="SKWD">—</span> | <span class="js-pnl" data-ticker="SKWD">—</span> |
| [**PLTR**](../snapshots/PLTR-2026-12-18.md) Palantir | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-24 | $161.18 | $194.80 | 🟢 +20.9% | +1.8R | -26.6% | +29.5% | 23일 | <span class="js-shares" data-ticker="PLTR">—</span> | <span class="js-pnl" data-ticker="PLTR">—</span> |
| [**BR**](../snapshots/BR-2026-12-18.md) Broadridge Financial Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-04 | $180.62 | $191.05 | 🟢 +5.8% | +1.1R | -10.4% | +19.3% | 13일 | <span class="js-shares" data-ticker="BR">—</span> | <span class="js-pnl" data-ticker="BR">—</span> |
| [**HUM**](../snapshots/HUM-2026-12-18.md) Humana | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $404.07 | $429.37 | 🟢 +6.3% | +0.9R | -12.4% | +26.5% | 73일 | <span class="js-shares" data-ticker="HUM">—</span> | <span class="js-pnl" data-ticker="HUM">—</span> |
| [**SJM**](../snapshots/SJM-2026-12-18.md) J M Smucker | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-08 | $119.45 | $123.81 | 🟢 +3.7% | +0.7R | -8.2% | +20.0% | 70일 | <span class="js-shares" data-ticker="SJM">—</span> | <span class="js-pnl" data-ticker="SJM">—</span> |
| [**AAPL**](../snapshots/AAPL-2026-12-18.md) Apple | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 07-13 | $318.73 | $328.73 | 🟢 +3.1% | +0.6R | -7.8% | +20.8% | 관측 158일 | <span class="js-shares" data-ticker="AAPL">—</span> | <span class="js-pnl" data-ticker="AAPL">—</span> |
| [**REGN**](../snapshots/REGN-2026-12-18.md) Regeneron Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-15 | $1,010.46 | $1,023.72 | 🟢 +1.3% | +0.2R | -6.7% | +25.8% | 2일 | <span class="js-shares" data-ticker="REGN">—</span> | <span class="js-pnl" data-ticker="REGN">—</span> |
| [**ZBRA**](../snapshots/ZBRA-2026-12-18.md) Zebra Technologies | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-17 | $323.18 | $323.18 | ⚪ +0.0% | +0.0R | -7.5% | +37.4% | 0일 | <span class="js-shares" data-ticker="ZBRA">—</span> | <span class="js-pnl" data-ticker="ZBRA">—</span> |
| [**ICE**](../snapshots/ICE-2026-12-18.md) Intercontinental Exchange | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-09 | $174.05 | $173.96 | 🔴 -0.1% | -0.0R | -4.5% | +23.1% | 38일 | <span class="js-shares" data-ticker="ICE">—</span> | <span class="js-pnl" data-ticker="ICE">—</span> |
| [**GEN**](../snapshots/GEN-2026-12-18.md) Gen Digital | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-11 | $31.32 | $30.85 | 🔴 -1.5% | -0.2R | -5.6% | +37.3% | 6일 | <span class="js-shares" data-ticker="GEN">—</span> | <span class="js-pnl" data-ticker="GEN">—</span> |
| [**DLTR**](../snapshots/DLTR-2026-12-18.md) Dollar Tree | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $150.17 | $147.50 | 🔴 -1.8% | -0.2R | -5.9% | +40.1% | 10일 | <span class="js-shares" data-ticker="DLTR">—</span> | <span class="js-pnl" data-ticker="DLTR">—</span> |
| [**VRTX**](../snapshots/VRTX-2026-12-18.md) Vertex Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-23 | $538.54 | $528.35 | 🔴 -1.9% | -0.3R | -4.0% | +31.6% | 24일 | <span class="js-shares" data-ticker="VRTX">—</span> | <span class="js-pnl" data-ticker="VRTX">—</span> |
| [**OMC**](../snapshots/OMC-2026-12-18.md) Omnicom Group | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-04 | $87.51 | $85.70 | 🔴 -2.1% | -0.4R | -3.7% | +31.2% | 43일 | <span class="js-shares" data-ticker="OMC">—</span> | <span class="js-pnl" data-ticker="OMC">—</span> |
| [**SWKS**](../snapshots/SWKS-2026-12-18.md) Skyworks Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $83.91 | $78.69 | 🔴 -6.2% | -0.6R | -4.3% | +61.2% | 73일 | <span class="js-shares" data-ticker="SWKS">—</span> | <span class="js-pnl" data-ticker="SWKS">—</span> |
| [**RTX**](../snapshots/RTX-2026-12-18.md) RTX | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $203.16 | $196.61 | 🔴 -3.2% | -0.7R | -1.3% | +26.7% | 10일 | <span class="js-shares" data-ticker="RTX">—</span> | <span class="js-pnl" data-ticker="RTX">—</span> |
| [**PSA**](../snapshots/PSA-2026-12-18.md) Public Storage | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-02 | $333.24 | $323.35 | 🔴 -3.0% | -0.7R | -1.1% | +24.0% | 45일 | <span class="js-shares" data-ticker="PSA">—</span> | <span class="js-pnl" data-ticker="PSA">—</span> |
| [**ALLE**](../snapshots/ALLE-2026-12-18.md) Allegion | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-17 | $186.75 | $180.12 | 🔴 -3.6% | -0.8R | -1.2% | +28.1% | 30일 | <span class="js-shares" data-ticker="ALLE">—</span> | <span class="js-pnl" data-ticker="ALLE">—</span> |
| [**PYPL**](../snapshots/PYPL-2026-12-18.md) PayPal | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-29 | $56.95 | $54.24 | 🔴 -4.8% | -0.9R | -0.3% | +31.6% | 49일 | <span class="js-shares" data-ticker="PYPL">—</span> | <span class="js-pnl" data-ticker="PYPL">—</span> |
| [**LLY**](../snapshots/LLY-2026-12-18.md) Eli Lilly | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-16 | $1,431.67 | $1,325.75 | 🔴 -7.4% | -1.2R | +1.5% | +40.5% | 31일 | <span class="js-shares" data-ticker="LLY">—</span> | <span class="js-pnl" data-ticker="LLY">—</span> |
| [**DOCU**](../snapshots/DOCU-2026-12-18.md) DocuSign | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-23 | $85.27 | $78.32 | 🔴 -8.2% | -1.2R | +1.7% | +44.5% | 55일 | <span class="js-shares" data-ticker="DOCU">—</span> | <span class="js-pnl" data-ticker="DOCU">—</span> |
| [**NDSN**](../snapshots/NDSN-2026-12-18.md) Nordson | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $334.43 | $318.60 | 🔴 -4.7% | -1.3R | +1.1% | +24.4% | 73일 | <span class="js-shares" data-ticker="NDSN">—</span> | <span class="js-pnl" data-ticker="NDSN">—</span> |
| [**BBY**](../snapshots/BBY-2026-12-18.md) Best Buy | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $104.10 | $93.44 | 🔴 -10.2% | -1.4R | +3.4% | +51.6% | 37일 | <span class="js-shares" data-ticker="BBY">—</span> | <span class="js-pnl" data-ticker="BBY">—</span> |
| [**PSX**](../snapshots/PSX-2026-12-18.md) Phillips 66 | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $269.72 | $241.53 | 🔴 -10.5% | -1.7R | +4.7% | +46.5% | 73일 | <span class="js-shares" data-ticker="PSX">—</span> | <span class="js-pnl" data-ticker="PSX">—</span> |

**합계** 27포지션 · 평균 +0.4R · 양의 R 11/27

<script type="application/json" id="pos-data">
[{"ticker": "LH", "entry": 308.6499938964844, "stop": 294.24045744138505, "current": 381.8800048828125, "r": 5.082051821341767}, {"ticker": "ADP", "entry": 260.260009765625, "stop": 248.3662021038046, "current": 306.510009765625, "r": 3.8885781000532185}, {"ticker": "KO", "entry": 82.6500015258789, "stop": 79.58074854770946, "current": 92.80999755859375, "r": 3.3102504436680356}, {"ticker": "XLV", "entry": 165.36000061035156, "stop": 160.2250376804351, "current": 177.8000030517578, "r": 2.422608032655966}, {"ticker": "SKWD", "entry": 55.0099983215332, "stop": 51.816288771641226, "current": 61.70000076293945, "r": 2.094743537850062}, {"ticker": "PLTR", "entry": 161.17999267578125, "stop": 142.97678821615244, "current": 194.8000030517578, "r": 1.8469281301838505}, {"ticker": "BR", "entry": 180.6199951171875, "stop": 171.1653762959205, "current": 191.0500030517578, "r": 1.103165355657629}, {"ticker": "HUM", "entry": 404.07000732421875, "stop": 376.2195775037673, "current": 429.3699951171875, "r": 0.9084236026544258}, {"ticker": "SJM", "entry": 119.44999694824219, "stop": 113.63428139942769, "current": 123.80999755859375, "r": 0.7496928922598918}, {"ticker": "AAPL", "entry": 318.7300109863281, "stop": 303.02416303776556, "current": 328.7300109863281, "r": 0.6367055145796966}, {"ticker": "REGN", "entry": 1010.4600219726562, "stop": 955.0830802562684, "current": 1023.719970703125, "r": 0.23944891717529979}, {"ticker": "ZBRA", "entry": 323.17999267578125, "stop": 299.00830993316214, "current": 323.17999267578125, "r": 0.0}, {"ticker": "ICE", "entry": 174.0500030517578, "stop": 166.04758127805644, "current": 173.9600067138672, "r": -0.011246137786236537}, {"ticker": "GEN", "entry": 31.31999969482422, "stop": 29.110954858905366, "current": 30.850000381469727, "r": -0.21276132820500035}, {"ticker": "DLTR", "entry": 150.1699981689453, "stop": 138.8612122009374, "current": 147.5, "r": -0.23609945192159654}, {"ticker": "VRTX", "entry": 538.5399780273438, "stop": 507.2052884557284, "current": 528.3499755859375, "r": -0.3251987679059985}, {"ticker": "OMC", "entry": 87.51000213623047, "stop": 82.52298586621299, "current": 85.69999694824219, "r": -0.362943509703436}, {"ticker": "SWKS", "entry": 83.91000366210938, "stop": 75.31621799170047, "current": 78.69000244140625, "r": -0.6074158026394844}, {"ticker": "RTX", "entry": 203.16000366210938, "stop": 193.9815594859226, "current": 196.61000061035156, "r": -0.7136289033332697}, {"ticker": "PSA", "entry": 333.239990234375, "stop": 319.71498797053954, "current": 323.3450012207031, "r": -0.7316071983315013}, {"ticker": "ALLE", "entry": 186.75, "stop": 177.97017673221018, "current": 180.11500549316406, "r": -0.7557093468131038}, {"ticker": "PYPL", "entry": 56.95000076293945, "stop": 54.0682841670979, "current": 54.2400016784668, "r": -0.9404113813215731}, {"ticker": "LLY", "entry": 1431.6700439453125, "stop": 1345.3723470477985, "current": 1325.75, "r": -1.2273797303200538}, {"ticker": "DOCU", "entry": 85.2699966430664, "stop": 79.68353783727808, "current": 78.31999969482422, "r": -1.2440791545873484}, {"ticker": "NDSN", "entry": 334.42999267578125, "stop": 322.0358625562242, "current": 318.6000061035156, "r": -1.277216425805229}, {"ticker": "BBY", "entry": 104.09500122070312, "stop": 96.58620672795256, "current": 93.44000244140625, "r": -1.4190025828491961}, {"ticker": "PSX", "entry": 269.7200012207031, "stop": 252.91199946436447, "current": 241.52999877929688, "r": -1.6771775045046744}]
</script>

!!! warning "투자 유의 / Disclaimer"
    자동 규칙이 낸 신호를 기록한 개인 사이트입니다. **투자 자문이 아니며**, 매매 판단과 책임은 본인에게 있습니다.
    수치는 yfinance 기준이며 늦거나 틀릴 수 있습니다.

