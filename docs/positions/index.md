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
| [**LH**](../snapshots/LH-2026-12-14.md) Labcorp | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $308.65 | $377.94 | 🟢 +22.4% | +4.8R | -22.1% | +0.7% | 67일 | <span class="js-shares" data-ticker="LH">—</span> | <span class="js-pnl" data-ticker="LH">—</span> |
| [**ADP**](../snapshots/ADP-2026-12-14.md) Automatic Data Processing | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $260.26 | $311.30 | 🟢 +19.6% | +4.3R | -20.2% | +2.7% | 67일 | <span class="js-shares" data-ticker="ADP">—</span> | <span class="js-pnl" data-ticker="ADP">—</span> |
| [**KO**](../snapshots/KO-2026-12-14.md) Coca-Cola | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 06-30 | $82.65 | $94.18 | 🟢 +14.0% | +3.8R | -15.5% | +4.1% | 관측 167일 | <span class="js-shares" data-ticker="KO">—</span> | <span class="js-pnl" data-ticker="KO">—</span> |
| [**XLV**](../snapshots/XLV-2026-12-14.md) 헬스케어 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 09-11 | $165.36 | $179.46 | 🟢 +8.5% | +2.7R | -10.7% | +6.4% | 91일 | <span class="js-shares" data-ticker="XLV">—</span> | <span class="js-pnl" data-ticker="XLV">—</span> |
| [**SJM**](../snapshots/SJM-2026-12-14.md) J M Smucker | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-08 | $119.45 | $130.23 | 🟢 +9.0% | +1.9R | -12.7% | +14.1% | 64일 | <span class="js-shares" data-ticker="SJM">—</span> | <span class="js-pnl" data-ticker="SJM">—</span> |
| [**BR**](../snapshots/BR-2026-12-14.md) Broadridge Financial Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-04 | $180.62 | $196.97 | 🟢 +9.1% | +1.7R | -13.1% | +15.7% | 7일 | <span class="js-shares" data-ticker="BR">—</span> | <span class="js-pnl" data-ticker="BR">—</span> |
| [**SKWD**](../snapshots/SKWD-2026-12-14.md) Skyward Specialty Insurance | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-02 | $55.01 | $59.98 | 🟢 +9.0% | +1.6R | -13.6% | +18.3% | 70일 | <span class="js-shares" data-ticker="SKWD">—</span> | <span class="js-pnl" data-ticker="SKWD">—</span> |
| [**AAPL**](../snapshots/AAPL-2026-12-14.md) Apple | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 07-13 | $318.73 | $338.65 | 🟢 +6.2% | +1.3R | -10.5% | +17.3% | 관측 154일 | <span class="js-shares" data-ticker="AAPL">—</span> | <span class="js-pnl" data-ticker="AAPL">—</span> |
| [**PLTR**](../snapshots/PLTR-2026-12-14.md) Palantir | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-24 | $161.18 | $179.83 | 🟢 +11.6% | +1.0R | -20.5% | +40.2% | 17일 | <span class="js-shares" data-ticker="PLTR">—</span> | <span class="js-pnl" data-ticker="PLTR">—</span> |
| [**CSCO**](../snapshots/CSCO-2026-12-14.md) Cisco Systems | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $110.64 | $117.58 | 🟢 +6.3% | +0.9R | -12.6% | +27.5% | 4일 | <span class="js-shares" data-ticker="CSCO">—</span> | <span class="js-pnl" data-ticker="CSCO">—</span> |
| [**ICE**](../snapshots/ICE-2026-12-14.md) Intercontinental Exchange | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-09 | $174.05 | $180.04 | 🟢 +3.4% | +0.7R | -7.8% | +18.9% | 32일 | <span class="js-shares" data-ticker="ICE">—</span> | <span class="js-pnl" data-ticker="ICE">—</span> |
| [**OMC**](../snapshots/OMC-2026-12-14.md) Omnicom Group | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-04 | $87.51 | $89.95 | 🟢 +2.8% | +0.5R | -8.3% | +25.0% | 37일 | <span class="js-shares" data-ticker="OMC">—</span> | <span class="js-pnl" data-ticker="OMC">—</span> |
| [**HUM**](../snapshots/HUM-2026-12-14.md) Humana | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $404.07 | $414.77 | 🟢 +2.6% | +0.4R | -9.3% | +31.0% | 67일 | <span class="js-shares" data-ticker="HUM">—</span> | <span class="js-pnl" data-ticker="HUM">—</span> |
| [**RTX**](../snapshots/RTX-2026-12-14.md) RTX | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $203.16 | $206.04 | 🟢 +1.4% | +0.3R | -5.9% | +20.9% | 4일 | <span class="js-shares" data-ticker="RTX">—</span> | <span class="js-pnl" data-ticker="RTX">—</span> |
| [**GEN**](../snapshots/GEN-2026-12-14.md) Gen Digital | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-11 | $31.32 | $31.32 | ⚪ +0.0% | +0.0R | -7.1% | +35.3% | 0일 | <span class="js-shares" data-ticker="GEN">—</span> | <span class="js-pnl" data-ticker="GEN">—</span> |
| [**HSIC**](../snapshots/HSIC-2026-12-14.md) Henry Schein | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-11 | $86.68 | $86.68 | ⚪ +0.0% | +0.0R | -5.4% | +26.8% | 0일 | <span class="js-shares" data-ticker="HSIC">—</span> | <span class="js-pnl" data-ticker="HSIC">—</span> |
| [**UAL**](../snapshots/UAL-2026-12-14.md) United Airlines | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-11 | $113.19 | $113.19 | ⚪ +0.0% | +0.0R | -8.9% | +44.7% | 0일 | <span class="js-shares" data-ticker="UAL">—</span> | <span class="js-pnl" data-ticker="UAL">—</span> |
| [**ALLE**](../snapshots/ALLE-2026-12-14.md) Allegion | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-17 | $186.75 | $186.15 | 🔴 -0.3% | -0.1R | -4.4% | +23.9% | 24일 | <span class="js-shares" data-ticker="ALLE">—</span> | <span class="js-pnl" data-ticker="ALLE">—</span> |
| [**PSA**](../snapshots/PSA-2026-12-14.md) Public Storage | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-02 | $333.24 | $330.56 | 🔴 -0.8% | -0.2R | -3.3% | +21.3% | 39일 | <span class="js-shares" data-ticker="PSA">—</span> | <span class="js-pnl" data-ticker="PSA">—</span> |
| [**DLTR**](../snapshots/DLTR-2026-12-14.md) Dollar Tree | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $150.17 | $147.88 | 🔴 -1.5% | -0.2R | -6.1% | +39.8% | 4일 | <span class="js-shares" data-ticker="DLTR">—</span> | <span class="js-pnl" data-ticker="DLTR">—</span> |
| [**DE**](../snapshots/DE-2026-12-14.md) Deere | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-25 | $641.02 | $629.22 | 🔴 -1.8% | -0.3R | -5.3% | +37.7% | 16일 | <span class="js-shares" data-ticker="DE">—</span> | <span class="js-pnl" data-ticker="DE">—</span> |
| [**PPG**](../snapshots/PPG-2026-12-14.md) PPG Industries | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-05 | $123.32 | $120.52 | 🔴 -2.3% | -0.4R | -3.5% | +31.6% | 36일 | <span class="js-shares" data-ticker="PPG">—</span> | <span class="js-pnl" data-ticker="PPG">—</span> |
| [**PYPL**](../snapshots/PYPL-2026-12-14.md) PayPal | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-29 | $56.95 | $55.49 | 🔴 -2.6% | -0.5R | -2.6% | +28.6% | 43일 | <span class="js-shares" data-ticker="PYPL">—</span> | <span class="js-pnl" data-ticker="PYPL">—</span> |
| [**VRTX**](../snapshots/VRTX-2026-12-14.md) Vertex Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-23 | $538.54 | $521.38 | 🔴 -3.2% | -0.5R | -2.7% | +33.3% | 18일 | <span class="js-shares" data-ticker="VRTX">—</span> | <span class="js-pnl" data-ticker="VRTX">—</span> |
| [**DOCU**](../snapshots/DOCU-2026-12-14.md) DocuSign | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-23 | $85.27 | $81.94 | 🔴 -3.9% | -0.6R | -2.8% | +38.2% | 49일 | <span class="js-shares" data-ticker="DOCU">—</span> | <span class="js-pnl" data-ticker="DOCU">—</span> |
| [**ED**](../snapshots/ED-2026-12-14.md) Consolidated Edison | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $119.28 | $116.56 | 🔴 -2.3% | -0.6R | -1.5% | +21.3% | 31일 | <span class="js-shares" data-ticker="ED">—</span> | <span class="js-pnl" data-ticker="ED">—</span> |
| [**LLY**](../snapshots/LLY-2026-12-14.md) Eli Lilly | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-16 | $1,431.67 | $1,374.86 | 🔴 -4.0% | -0.7R | -2.1% | +35.5% | 25일 | <span class="js-shares" data-ticker="LLY">—</span> | <span class="js-pnl" data-ticker="LLY">—</span> |
| [**SWKS**](../snapshots/SWKS-2026-12-14.md) Skyworks Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $83.91 | $78.21 | 🔴 -6.8% | -0.7R | -3.7% | +62.2% | 67일 | <span class="js-shares" data-ticker="SWKS">—</span> | <span class="js-pnl" data-ticker="SWKS">—</span> |
| [**NDSN**](../snapshots/NDSN-2026-12-14.md) Nordson | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $334.43 | $325.99 | 🔴 -2.5% | -0.7R | -1.2% | +21.6% | 67일 | <span class="js-shares" data-ticker="NDSN">—</span> | <span class="js-pnl" data-ticker="NDSN">—</span> |
| [**BBY**](../snapshots/BBY-2026-12-14.md) Best Buy | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $104.10 | $97.54 | 🔴 -6.3% | -0.9R | -1.0% | +45.2% | 31일 | <span class="js-shares" data-ticker="BBY">—</span> | <span class="js-pnl" data-ticker="BBY">—</span> |
| [**XLP**](../snapshots/XLP-2026-12-14.md) 필수소비재 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-04 | $91.96 | $89.28 | 🔴 -2.9% | -1.0R | -0.1% | +18.7% | 37일 | <span class="js-shares" data-ticker="XLP">—</span> | <span class="js-pnl" data-ticker="XLP">—</span> |
| [**PSX**](../snapshots/PSX-2026-12-14.md) Phillips 66 | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $269.72 | $236.42 | 🔴 -12.3% | -2.0R | +7.0% | +49.6% | 67일 | <span class="js-shares" data-ticker="PSX">—</span> | <span class="js-pnl" data-ticker="PSX">—</span> |

**합계** 32포지션 · 평균 +0.5R · 양의 R 14/32

<script type="application/json" id="pos-data">
[{"ticker": "LH", "entry": 308.6499938964844, "stop": 294.24045744138505, "current": 377.94000244140625, "r": 4.808621620885045}, {"ticker": "ADP", "entry": 260.260009765625, "stop": 248.3662021038046, "current": 311.29998779296875, "r": 4.291306827769219}, {"ticker": "KO", "entry": 82.6500015258789, "stop": 79.58074854770946, "current": 94.18000030517578, "r": 3.756614023446697}, {"ticker": "XLV", "entry": 165.36000061035156, "stop": 160.2250376804351, "current": 179.4600067138672, "r": 2.7458827446189553}, {"ticker": "SJM", "entry": 119.44999694824219, "stop": 113.63428139942769, "current": 130.22999572753906, "r": 1.853598011940994}, {"ticker": "BR", "entry": 180.6199951171875, "stop": 171.1653762959205, "current": 196.97000122070312, "r": 1.7293141492640949}, {"ticker": "SKWD", "entry": 55.0099983215332, "stop": 51.816288771641226, "current": 59.97999954223633, "r": 1.556184475470297}, {"ticker": "AAPL", "entry": 318.7300109863281, "stop": 303.02416303776556, "current": 338.6499938964844, "r": 1.2683162969229798}, {"ticker": "PLTR", "entry": 161.17999267578125, "stop": 142.97678821615244, "current": 179.8300018310547, "r": 1.0245453868650192}, {"ticker": "CSCO", "entry": 110.63999938964844, "stop": 102.78272363177024, "current": 117.58000183105469, "r": 0.8832580980052491}, {"ticker": "ICE", "entry": 174.0500030517578, "stop": 166.04758127805644, "current": 180.0399932861328, "r": 0.7485221853789445}, {"ticker": "OMC", "entry": 87.51000213623047, "stop": 82.52298586621299, "current": 89.94999694824219, "r": 0.48926947094222484}, {"ticker": "HUM", "entry": 404.07000732421875, "stop": 376.2195775037673, "current": 414.7699890136719, "r": 0.3841944902981639}, {"ticker": "RTX", "entry": 203.16000366210938, "stop": 193.9815594859226, "current": 206.0399932861328, "r": 0.3137775388442726}, {"ticker": "GEN", "entry": 31.31999969482422, "stop": 29.110954858905366, "current": 31.31999969482422, "r": 0.0}, {"ticker": "HSIC", "entry": 86.68000030517578, "stop": 82.03497952642543, "current": 86.68000030517578, "r": 0.0}, {"ticker": "UAL", "entry": 113.19000244140625, "stop": 103.07879416848512, "current": 113.19000244140625, "r": 0.0}, {"ticker": "ALLE", "entry": 186.75, "stop": 177.97017673221018, "current": 186.14999389648438, "r": -0.0683392005983586}, {"ticker": "PSA", "entry": 333.239990234375, "stop": 319.71498797053954, "current": 330.55999755859375, "r": -0.1981509964658039}, {"ticker": "DLTR", "entry": 150.1699981689453, "stop": 138.8612122009374, "current": 147.8800048828125, "r": -0.2024968279186737}, {"ticker": "DE", "entry": 641.02001953125, "stop": 595.9747414979026, "current": 629.219970703125, "r": -0.26195972903950854}, {"ticker": "PPG", "entry": 123.31999969482422, "stop": 116.26603572274874, "current": 120.5199966430664, "r": -0.39694036754967593}, {"ticker": "PYPL", "entry": 56.95000076293945, "stop": 54.0682841670979, "current": 55.4900016784668, "r": -0.5066421474545765}, {"ticker": "VRTX", "entry": 538.5399780273438, "stop": 507.2052884557284, "current": 521.3800048828125, "r": -0.5476350134349403}, {"ticker": "DOCU", "entry": 85.2699966430664, "stop": 79.68353783727808, "current": 81.94000244140625, "r": -0.5960831928465726}, {"ticker": "ED", "entry": 119.27999877929688, "stop": 114.85268919586858, "current": 116.55999755859375, "r": -0.6143688778585223}, {"ticker": "LLY", "entry": 1431.6700439453125, "stop": 1345.3723470477985, "current": 1374.8599853515625, "r": -0.6583032993478014}, {"ticker": "SWKS", "entry": 83.91000366210938, "stop": 75.31621799170047, "current": 78.20999908447266, "r": -0.6632705068807591}, {"ticker": "NDSN", "entry": 334.42999267578125, "stop": 322.0358625562242, "current": 325.989990234375, "r": -0.6809677129408632}, {"ticker": "BBY", "entry": 104.09500122070312, "stop": 96.58620672795256, "current": 97.54000091552734, "r": -0.8729763894196818}, {"ticker": "XLP", "entry": 91.95999908447266, "stop": 89.1483521242496, "current": 89.27999877929688, "r": -0.9531780992031685}, {"ticker": "PSX", "entry": 269.7200012207031, "stop": 252.91199946436447, "current": 236.4199981689453, "r": -1.9811994033853355}]
</script>

!!! warning "투자 유의 / Disclaimer"
    자동 규칙이 낸 신호를 기록한 개인 사이트입니다. **투자 자문이 아니며**, 매매 판단과 책임은 본인에게 있습니다.
    수치는 yfinance 기준이며 늦거나 틀릴 수 있습니다.

