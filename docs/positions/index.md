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
| [**LH**](../snapshots/LH-2026-12-15.md) Labcorp | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $308.65 | $375.30 | 🟢 +21.6% | +4.6R | -21.6% | +1.4% | 70일 | <span class="js-shares" data-ticker="LH">—</span> | <span class="js-pnl" data-ticker="LH">—</span> |
| [**ADP**](../snapshots/ADP-2026-12-15.md) Automatic Data Processing | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $260.26 | $308.40 | 🟢 +18.5% | +4.0R | -19.5% | +3.7% | 70일 | <span class="js-shares" data-ticker="ADP">—</span> | <span class="js-pnl" data-ticker="ADP">—</span> |
| [**KO**](../snapshots/KO-2026-12-15.md) Coca-Cola | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 06-30 | $82.65 | $93.42 | 🟢 +13.0% | +3.5R | -14.8% | +4.9% | 관측 168일 | <span class="js-shares" data-ticker="KO">—</span> | <span class="js-pnl" data-ticker="KO">—</span> |
| [**XLV**](../snapshots/XLV-2026-12-15.md) 헬스케어 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 09-11 | $165.36 | $178.40 | 🟢 +7.9% | +2.5R | -10.2% | +7.1% | 94일 | <span class="js-shares" data-ticker="XLV">—</span> | <span class="js-pnl" data-ticker="XLV">—</span> |
| [**SKWD**](../snapshots/SKWD-2026-12-15.md) Skyward Specialty Insurance | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-02 | $55.01 | $60.69 | 🟢 +10.3% | +1.8R | -14.6% | +17.0% | 73일 | <span class="js-shares" data-ticker="SKWD">—</span> | <span class="js-pnl" data-ticker="SKWD">—</span> |
| [**BR**](../snapshots/BR-2026-12-15.md) Broadridge Financial Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-04 | $180.62 | $193.80 | 🟢 +7.3% | +1.4R | -11.7% | +17.6% | 10일 | <span class="js-shares" data-ticker="BR">—</span> | <span class="js-pnl" data-ticker="BR">—</span> |
| [**SJM**](../snapshots/SJM-2026-12-15.md) J M Smucker | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-08 | $119.45 | $127.45 | 🟢 +6.7% | +1.4R | -10.8% | +16.5% | 67일 | <span class="js-shares" data-ticker="SJM">—</span> | <span class="js-pnl" data-ticker="SJM">—</span> |
| [**CSCO**](../snapshots/CSCO-2026-12-15.md) Cisco Systems | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $110.64 | $119.01 | 🟢 +7.6% | +1.1R | -13.6% | +26.0% | 7일 | <span class="js-shares" data-ticker="CSCO">—</span> | <span class="js-pnl" data-ticker="CSCO">—</span> |
| [**AAPL**](../snapshots/AAPL-2026-12-15.md) Apple | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 07-13 | $318.73 | $332.67 | 🟢 +4.4% | +0.9R | -8.9% | +19.4% | 관측 155일 | <span class="js-shares" data-ticker="AAPL">—</span> | <span class="js-pnl" data-ticker="AAPL">—</span> |
| [**PLTR**](../snapshots/PLTR-2026-12-15.md) Palantir | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-24 | $161.18 | $175.89 | 🟢 +9.1% | +0.8R | -18.7% | +43.4% | 20일 | <span class="js-shares" data-ticker="PLTR">—</span> | <span class="js-pnl" data-ticker="PLTR">—</span> |
| [**OMC**](../snapshots/OMC-2026-12-15.md) Omnicom Group | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-04 | $87.51 | $89.72 | 🟢 +2.5% | +0.4R | -8.0% | +25.3% | 40일 | <span class="js-shares" data-ticker="OMC">—</span> | <span class="js-pnl" data-ticker="OMC">—</span> |
| [**ICE**](../snapshots/ICE-2026-12-15.md) Intercontinental Exchange | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-09 | $174.05 | $177.41 | 🟢 +1.9% | +0.4R | -6.4% | +20.7% | 35일 | <span class="js-shares" data-ticker="ICE">—</span> | <span class="js-pnl" data-ticker="ICE">—</span> |
| [**RTX**](../snapshots/RTX-2026-12-15.md) RTX | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $203.16 | $205.12 | 🟢 +1.0% | +0.2R | -5.4% | +21.4% | 7일 | <span class="js-shares" data-ticker="RTX">—</span> | <span class="js-pnl" data-ticker="RTX">—</span> |
| [**HUM**](../snapshots/HUM-2026-12-15.md) Humana | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $404.07 | $408.60 | 🟢 +1.1% | +0.2R | -7.9% | +33.0% | 70일 | <span class="js-shares" data-ticker="HUM">—</span> | <span class="js-pnl" data-ticker="HUM">—</span> |
| [**GEN**](../snapshots/GEN-2026-12-15.md) Gen Digital | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-11 | $31.32 | $31.00 | 🔴 -1.0% | -0.1R | -6.1% | +36.7% | 3일 | <span class="js-shares" data-ticker="GEN">—</span> | <span class="js-pnl" data-ticker="GEN">—</span> |
| [**VRTX**](../snapshots/VRTX-2026-12-15.md) Vertex Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-23 | $538.54 | $529.50 | 🔴 -1.7% | -0.3R | -4.2% | +31.3% | 21일 | <span class="js-shares" data-ticker="VRTX">—</span> | <span class="js-pnl" data-ticker="VRTX">—</span> |
| [**DLTR**](../snapshots/DLTR-2026-12-15.md) Dollar Tree | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $150.17 | $145.93 | 🔴 -2.8% | -0.4R | -4.8% | +41.7% | 7일 | <span class="js-shares" data-ticker="DLTR">—</span> | <span class="js-pnl" data-ticker="DLTR">—</span> |
| [**ALLE**](../snapshots/ALLE-2026-12-15.md) Allegion | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-17 | $186.75 | $182.45 | 🔴 -2.3% | -0.5R | -2.5% | +26.4% | 27일 | <span class="js-shares" data-ticker="ALLE">—</span> | <span class="js-pnl" data-ticker="ALLE">—</span> |
| [**PSA**](../snapshots/PSA-2026-12-15.md) Public Storage | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-02 | $333.24 | $324.74 | 🔴 -2.6% | -0.6R | -1.5% | +23.4% | 42일 | <span class="js-shares" data-ticker="PSA">—</span> | <span class="js-pnl" data-ticker="PSA">—</span> |
| [**ED**](../snapshots/ED-2026-12-15.md) Consolidated Edison | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $119.28 | $115.85 | 🔴 -2.9% | -0.8R | -0.9% | +22.1% | 34일 | <span class="js-shares" data-ticker="ED">—</span> | <span class="js-pnl" data-ticker="ED">—</span> |
| [**SWKS**](../snapshots/SWKS-2026-12-15.md) Skyworks Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $83.91 | $77.10 | 🔴 -8.1% | -0.8R | -2.3% | +64.6% | 70일 | <span class="js-shares" data-ticker="SWKS">—</span> | <span class="js-pnl" data-ticker="SWKS">—</span> |
| [**NDSN**](../snapshots/NDSN-2026-12-15.md) Nordson | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $334.43 | $324.52 | 🔴 -3.0% | -0.8R | -0.8% | +22.1% | 70일 | <span class="js-shares" data-ticker="NDSN">—</span> | <span class="js-pnl" data-ticker="NDSN">—</span> |
| [**LLY**](../snapshots/LLY-2026-12-15.md) Eli Lilly | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-16 | $1,431.67 | $1,362.58 | 🔴 -4.8% | -0.8R | -1.3% | +36.7% | 28일 | <span class="js-shares" data-ticker="LLY">—</span> | <span class="js-pnl" data-ticker="LLY">—</span> |
| [**DOCU**](../snapshots/DOCU-2026-12-15.md) DocuSign | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-23 | $85.27 | $80.70 | 🔴 -5.4% | -0.8R | -1.3% | +40.3% | 52일 | <span class="js-shares" data-ticker="DOCU">—</span> | <span class="js-pnl" data-ticker="DOCU">—</span> |
| [**PPG**](../snapshots/PPG-2026-12-15.md) PPG Industries | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-05 | $123.32 | $117.15 | 🔴 -5.0% | -0.9R | -0.8% | +35.4% | 39일 | <span class="js-shares" data-ticker="PPG">—</span> | <span class="js-pnl" data-ticker="PPG">—</span> |
| [**PYPL**](../snapshots/PYPL-2026-12-15.md) PayPal | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-29 | $56.95 | $54.39 | 🔴 -4.5% | -0.9R | -0.6% | +31.2% | 46일 | <span class="js-shares" data-ticker="PYPL">—</span> | <span class="js-pnl" data-ticker="PYPL">—</span> |
| [**BBY**](../snapshots/BBY-2026-12-15.md) Best Buy | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $104.10 | $94.19 | 🔴 -9.5% | -1.3R | +2.5% | +50.4% | 34일 | <span class="js-shares" data-ticker="BBY">—</span> | <span class="js-pnl" data-ticker="BBY">—</span> |
| [**PSX**](../snapshots/PSX-2026-12-15.md) Phillips 66 | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $269.72 | $234.29 | 🔴 -13.1% | -2.1R | +7.9% | +51.0% | 70일 | <span class="js-shares" data-ticker="PSX">—</span> | <span class="js-pnl" data-ticker="PSX">—</span> |

**합계** 28포지션 · 평균 +0.4R · 양의 R 14/28

<script type="application/json" id="pos-data">
[{"ticker": "LH", "entry": 308.6499938964844, "stop": 294.24045744138505, "current": 375.29998779296875, "r": 4.625408603820694}, {"ticker": "ADP", "entry": 260.260009765625, "stop": 248.3662021038046, "current": 308.3999938964844, "r": 4.047482984392849}, {"ticker": "KO", "entry": 82.6500015258789, "stop": 79.58074854770946, "current": 93.41999816894531, "r": 3.5089960715749857}, {"ticker": "XLV", "entry": 165.36000061035156, "stop": 160.2250376804351, "current": 178.39999389648438, "r": 2.539452273386701}, {"ticker": "SKWD", "entry": 55.0099983215332, "stop": 51.816288771641226, "current": 60.689998626708984, "r": 1.7784962021258004}, {"ticker": "BR", "entry": 180.6199951171875, "stop": 171.1653762959205, "current": 193.8000030517578, "r": 1.394028483192101}, {"ticker": "SJM", "entry": 119.44999694824219, "stop": 113.63428139942769, "current": 127.44999694824219, "r": 1.3755830959839086}, {"ticker": "CSCO", "entry": 110.63999938964844, "stop": 102.78272363177024, "current": 119.01000213623047, "r": 1.0652550584329104}, {"ticker": "AAPL", "entry": 318.7300109863281, "stop": 303.02416303776556, "current": 332.6700134277344, "r": 0.8875676427697794}, {"ticker": "PLTR", "entry": 161.17999267578125, "stop": 142.97678821615244, "current": 175.88999938964844, "r": 0.8080998456338356}, {"ticker": "OMC", "entry": 87.51000213623047, "stop": 82.52298586621299, "current": 89.7249984741211, "r": 0.44415261911364534}, {"ticker": "ICE", "entry": 174.0500030517578, "stop": 166.04758127805644, "current": 177.41000366210938, "r": 0.4198729716288694}, {"ticker": "RTX", "entry": 203.16000366210938, "stop": 193.9815594859226, "current": 205.125, "r": 0.21408817226221763}, {"ticker": "HUM", "entry": 404.07000732421875, "stop": 376.2195775037673, "current": 408.6000061035156, "r": 0.1626545374165233}, {"ticker": "GEN", "entry": 31.31999969482422, "stop": 29.110954858905366, "current": 31.0, "r": -0.1448588501333495}, {"ticker": "VRTX", "entry": 538.5399780273438, "stop": 507.2052884557284, "current": 529.5, "r": -0.28849744966143376}, {"ticker": "DLTR", "entry": 150.1699981689453, "stop": 138.8612122009374, "current": 145.92999267578125, "r": -0.3749302095873826}, {"ticker": "ALLE", "entry": 186.75, "stop": 177.97017673221018, "current": 182.4499969482422, "r": -0.4897596364533962}, {"ticker": "PSA", "entry": 333.239990234375, "stop": 319.71498797053954, "current": 324.739990234375, "r": -0.6284656988729808}, {"ticker": "ED", "entry": 119.27999877929688, "stop": 114.85268919586858, "current": 115.8499984741211, "r": -0.7747369458902291}, {"ticker": "SWKS", "entry": 83.91000366210938, "stop": 75.31621799170047, "current": 77.0999984741211, "r": -0.7924336781445761}, {"ticker": "NDSN", "entry": 334.42999267578125, "stop": 322.0358625562242, "current": 324.5199890136719, "r": -0.7995723432394887}, {"ticker": "LLY", "entry": 1431.6700439453125, "stop": 1345.3723470477985, "current": 1362.5799560546875, "r": -0.8006017584997136}, {"ticker": "DOCU", "entry": 85.2699966430664, "stop": 79.68353783727808, "current": 80.69999694824219, "r": -0.8180494752935584}, {"ticker": "PPG", "entry": 123.31999969482422, "stop": 116.26603572274874, "current": 117.15499877929688, "r": -0.8739768079242717}, {"ticker": "PYPL", "entry": 56.95000076293945, "stop": 54.0682841670979, "current": 54.38999938964844, "r": -0.8883598675127224}, {"ticker": "BBY", "entry": 104.09500122070312, "stop": 96.58620672795256, "current": 94.19000244140625, "r": -1.31911970541473}, {"ticker": "PSX", "entry": 269.7200012207031, "stop": 252.91199946436447, "current": 234.2899932861328, "r": -2.10792504952047}]
</script>

!!! warning "투자 유의 / Disclaimer"
    자동 규칙이 낸 신호를 기록한 개인 사이트입니다. **투자 자문이 아니며**, 매매 판단과 책임은 본인에게 있습니다.
    수치는 yfinance 기준이며 늦거나 틀릴 수 있습니다.

