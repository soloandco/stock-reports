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
| [**LH**](../snapshots/LH-2026-12-19.md) Labcorp | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $308.65 | $380.37 | 🟢 +23.2% | +5.0R | -22.6% | +0.1% | 74일 | <span class="js-shares" data-ticker="LH">—</span> | <span class="js-pnl" data-ticker="LH">—</span> |
| [**ADP**](../snapshots/ADP-2026-12-19.md) Automatic Data Processing | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $260.26 | $311.02 | 🟢 +19.5% | +4.3R | -20.1% | +2.8% | 74일 | <span class="js-shares" data-ticker="ADP">—</span> | <span class="js-pnl" data-ticker="ADP">—</span> |
| [**KO**](../snapshots/KO-2026-12-19.md) Coca-Cola | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 06-30 | $82.65 | $93.38 | 🟢 +13.0% | +3.5R | -14.8% | +4.9% | 관측 172일 | <span class="js-shares" data-ticker="KO">—</span> | <span class="js-pnl" data-ticker="KO">—</span> |
| [**XLV**](../snapshots/XLV-2026-12-19.md) 헬스케어 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 09-11 | $165.36 | $178.04 | 🟢 +7.7% | +2.5R | -10.0% | +7.3% | 98일 | <span class="js-shares" data-ticker="XLV">—</span> | <span class="js-pnl" data-ticker="XLV">—</span> |
| [**PLTR**](../snapshots/PLTR-2026-12-19.md) Palantir | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-24 | $161.18 | $204.26 | 🟢 +26.7% | +2.4R | -30.0% | +23.5% | 24일 | <span class="js-shares" data-ticker="PLTR">—</span> | <span class="js-pnl" data-ticker="PLTR">—</span> |
| [**SKWD**](../snapshots/SKWD-2026-12-19.md) Skyward Specialty Insurance | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-02 | $55.01 | $62.12 | 🟢 +12.9% | +2.2R | -16.6% | +14.3% | 77일 | <span class="js-shares" data-ticker="SKWD">—</span> | <span class="js-pnl" data-ticker="SKWD">—</span> |
| [**AAPL**](../snapshots/AAPL-2026-12-19.md) Apple | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 07-13 | $318.73 | $337.76 | 🟢 +6.0% | +1.2R | -10.3% | +17.6% | 관측 159일 | <span class="js-shares" data-ticker="AAPL">—</span> | <span class="js-pnl" data-ticker="AAPL">—</span> |
| [**BR**](../snapshots/BR-2026-12-19.md) Broadridge Financial Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-04 | $180.62 | $191.54 | 🟢 +6.0% | +1.2R | -10.6% | +19.0% | 14일 | <span class="js-shares" data-ticker="BR">—</span> | <span class="js-pnl" data-ticker="BR">—</span> |
| [**SJM**](../snapshots/SJM-2026-12-19.md) J M Smucker | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-08 | $119.45 | $125.44 | 🟢 +5.0% | +1.0R | -9.4% | +18.4% | 71일 | <span class="js-shares" data-ticker="SJM">—</span> | <span class="js-pnl" data-ticker="SJM">—</span> |
| [**HUM**](../snapshots/HUM-2026-12-19.md) Humana | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $404.07 | $431.75 | 🟢 +6.9% | +1.0R | -12.9% | +25.8% | 74일 | <span class="js-shares" data-ticker="HUM">—</span> | <span class="js-pnl" data-ticker="HUM">—</span> |
| [**REGN**](../snapshots/REGN-2026-12-19.md) Regeneron Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-15 | $1,010.46 | $1,029.90 | 🟢 +1.9% | +0.4R | -7.3% | +25.0% | 3일 | <span class="js-shares" data-ticker="REGN">—</span> | <span class="js-pnl" data-ticker="REGN">—</span> |
| [**GEN**](../snapshots/GEN-2026-12-19.md) Gen Digital | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-11 | $31.32 | $32.00 | 🟢 +2.2% | +0.3R | -9.0% | +32.4% | 7일 | <span class="js-shares" data-ticker="GEN">—</span> | <span class="js-pnl" data-ticker="GEN">—</span> |
| [**ICE**](../snapshots/ICE-2026-12-19.md) Intercontinental Exchange | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-09 | $174.05 | $176.32 | 🟢 +1.3% | +0.3R | -5.8% | +21.4% | 39일 | <span class="js-shares" data-ticker="ICE">—</span> | <span class="js-pnl" data-ticker="ICE">—</span> |
| [**ZBRA**](../snapshots/ZBRA-2026-12-19.md) Zebra Technologies | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-17 | $323.18 | $328.80 | 🟢 +1.7% | +0.2R | -9.1% | +35.0% | 1일 | <span class="js-shares" data-ticker="ZBRA">—</span> | <span class="js-pnl" data-ticker="ZBRA">—</span> |
| [**DLTR**](../snapshots/DLTR-2026-12-19.md) Dollar Tree | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $150.17 | $151.14 | 🟢 +0.6% | +0.1R | -8.1% | +36.8% | 11일 | <span class="js-shares" data-ticker="DLTR">—</span> | <span class="js-pnl" data-ticker="DLTR">—</span> |
| [**AMD**](../snapshots/AMD-2026-12-19.md) Advanced Micro Devices | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-18 | $512.84 | $512.84 | ⚪ +0.0% | +0.0R | -14.4% | +71.8% | 0일 | <span class="js-shares" data-ticker="AMD">—</span> | <span class="js-pnl" data-ticker="AMD">—</span> |
| [**RTX**](../snapshots/RTX-2026-12-19.md) RTX | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $203.16 | $201.79 | 🔴 -0.7% | -0.1R | -3.9% | +23.4% | 11일 | <span class="js-shares" data-ticker="RTX">—</span> | <span class="js-pnl" data-ticker="RTX">—</span> |
| [**OMC**](../snapshots/OMC-2026-12-19.md) Omnicom Group | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-04 | $87.51 | $86.28 | 🔴 -1.4% | -0.2R | -4.4% | +30.3% | 44일 | <span class="js-shares" data-ticker="OMC">—</span> | <span class="js-pnl" data-ticker="OMC">—</span> |
| [**SWKS**](../snapshots/SWKS-2026-12-19.md) Skyworks Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $83.91 | $81.02 | 🔴 -3.4% | -0.3R | -7.0% | +56.6% | 74일 | <span class="js-shares" data-ticker="SWKS">—</span> | <span class="js-pnl" data-ticker="SWKS">—</span> |
| [**VRTX**](../snapshots/VRTX-2026-12-19.md) Vertex Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-23 | $538.54 | $524.96 | 🔴 -2.5% | -0.4R | -3.4% | +32.4% | 25일 | <span class="js-shares" data-ticker="VRTX">—</span> | <span class="js-pnl" data-ticker="VRTX">—</span> |
| [**PYPL**](../snapshots/PYPL-2026-12-19.md) PayPal | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-29 | $56.95 | $55.37 | 🔴 -2.8% | -0.5R | -2.4% | +28.9% | 50일 | <span class="js-shares" data-ticker="PYPL">—</span> | <span class="js-pnl" data-ticker="PYPL">—</span> |
| [**ALLE**](../snapshots/ALLE-2026-12-19.md) Allegion | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-17 | $186.75 | $181.36 | 🔴 -2.9% | -0.6R | -1.9% | +27.2% | 31일 | <span class="js-shares" data-ticker="ALLE">—</span> | <span class="js-pnl" data-ticker="ALLE">—</span> |
| [**PSA**](../snapshots/PSA-2026-12-19.md) Public Storage | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-02 | $333.24 | $324.22 | 🔴 -2.7% | -0.7R | -1.4% | +23.6% | 46일 | <span class="js-shares" data-ticker="PSA">—</span> | <span class="js-pnl" data-ticker="PSA">—</span> |
| [**NDSN**](../snapshots/NDSN-2026-12-19.md) Nordson | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $334.43 | $324.57 | 🔴 -2.9% | -0.8R | -0.8% | +22.1% | 74일 | <span class="js-shares" data-ticker="NDSN">—</span> | <span class="js-pnl" data-ticker="NDSN">—</span> |
| [**DOCU**](../snapshots/DOCU-2026-12-19.md) DocuSign | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-23 | $85.27 | $80.64 | 🔴 -5.4% | -0.8R | -1.2% | +40.4% | 56일 | <span class="js-shares" data-ticker="DOCU">—</span> | <span class="js-pnl" data-ticker="DOCU">—</span> |
| [**BBY**](../snapshots/BBY-2026-12-19.md) Best Buy | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $104.10 | $95.94 | 🔴 -7.8% | -1.1R | +0.7% | +47.6% | 38일 | <span class="js-shares" data-ticker="BBY">—</span> | <span class="js-pnl" data-ticker="BBY">—</span> |
| [**LLY**](../snapshots/LLY-2026-12-19.md) Eli Lilly | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-16 | $1,431.67 | $1,315.88 | 🔴 -8.1% | -1.3R | +2.2% | +41.6% | 32일 | <span class="js-shares" data-ticker="LLY">—</span> | <span class="js-pnl" data-ticker="LLY">—</span> |
| [**PSX**](../snapshots/PSX-2026-12-19.md) Phillips 66 | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $269.72 | $246.57 | 🔴 -8.6% | -1.4R | +2.6% | +43.5% | 74일 | <span class="js-shares" data-ticker="PSX">—</span> | <span class="js-pnl" data-ticker="PSX">—</span> |

**합계** 28포지션 · 평균 +0.6R · 양의 R 15/28

<script type="application/json" id="pos-data">
[{"ticker": "LH", "entry": 308.6499938964844, "stop": 294.24045744138505, "current": 380.3699951171875, "r": 4.9772594312235805}, {"ticker": "ADP", "entry": 260.260009765625, "stop": 248.3662021038046, "current": 311.0199890136719, "r": 4.267765268391588}, {"ticker": "KO", "entry": 82.6500015258789, "stop": 79.58074854770946, "current": 93.37999725341797, "r": 3.4959632861344057}, {"ticker": "XLV", "entry": 165.36000061035156, "stop": 160.2250376804351, "current": 178.0399932861328, "r": 2.469344540329041}, {"ticker": "PLTR", "entry": 161.17999267578125, "stop": 142.97678821615244, "current": 204.25999450683594, "r": 2.3666163793631947}, {"ticker": "SKWD", "entry": 55.0099983215332, "stop": 51.816288771641226, "current": 62.119998931884766, "r": 2.226251479440905}, {"ticker": "AAPL", "entry": 318.7300109863281, "stop": 303.02416303776556, "current": 337.760009765625, "r": 1.2116505165223215}, {"ticker": "BR", "entry": 180.6199951171875, "stop": 171.1653762959205, "current": 191.53500366210938, "r": 1.154463099069623}, {"ticker": "SJM", "entry": 119.44999694824219, "stop": 113.63428139942769, "current": 125.44499969482422, "r": 1.0308280548219184}, {"ticker": "HUM", "entry": 404.07000732421875, "stop": 376.2195775037673, "current": 431.75, "r": 0.99388026878691}, {"ticker": "REGN", "entry": 1010.4600219726562, "stop": 955.0830802562684, "current": 1029.9000244140625, "r": 0.3510486826984403}, {"ticker": "GEN", "entry": 31.31999969482422, "stop": 29.110954858905366, "current": 32.0, "r": 0.3078254882467947}, {"ticker": "ICE", "entry": 174.0500030517578, "stop": 166.04758127805644, "current": 176.3249969482422, "r": 0.28428817685675656}, {"ticker": "ZBRA", "entry": 323.17999267578125, "stop": 299.00830993316214, "current": 328.79998779296875, "r": 0.23250326330315504}, {"ticker": "DLTR", "entry": 150.1699981689453, "stop": 138.8612122009374, "current": 151.13999938964844, "r": 0.0857741249544573}, {"ticker": "AMD", "entry": 512.8400268554688, "stop": 439.21381862824023, "current": 512.8400268554688, "r": 0.0}, {"ticker": "RTX", "entry": 203.16000366210938, "stop": 193.9815594859226, "current": 201.7899932861328, "r": -0.1492639002513101}, {"ticker": "OMC", "entry": 87.51000213623047, "stop": 82.52298586621299, "current": 86.27999877929688, "r": -0.2466411357685992}, {"ticker": "SWKS", "entry": 83.91000366210938, "stop": 75.31621799170047, "current": 81.0199966430664, "r": -0.3362903299990559}, {"ticker": "VRTX", "entry": 538.5399780273438, "stop": 507.2052884557284, "current": 524.9600219726562, "r": -0.4333840941251564}, {"ticker": "PYPL", "entry": 56.95000076293945, "stop": 54.0682841670979, "current": 55.369998931884766, "r": -0.5482849470120349}, {"ticker": "ALLE", "entry": 186.75, "stop": 177.97017673221018, "current": 181.36000061035156, "r": -0.6139075042002846}, {"ticker": "PSA", "entry": 333.239990234375, "stop": 319.71498797053954, "current": 324.2200012207031, "r": -0.6669121999181062}, {"ticker": "NDSN", "entry": 334.42999267578125, "stop": 322.0358625562242, "current": 324.57000732421875, "r": -0.7955366981345572}, {"ticker": "DOCU", "entry": 85.2699966430664, "stop": 79.68353783727808, "current": 80.63999938964844, "r": -0.828789294681752}, {"ticker": "BBY", "entry": 104.09500122070312, "stop": 96.58620672795256, "current": 95.94000244140625, "r": -1.086059658067642}, {"ticker": "LLY", "entry": 1431.6700439453125, "stop": 1345.3723470477985, "current": 1315.8759765625, "r": -1.3417978873796363}, {"ticker": "PSX", "entry": 269.7200012207031, "stop": 252.91199946436447, "current": 246.57000732421875, "r": -1.3773198166018765}]
</script>

!!! warning "투자 유의 / Disclaimer"
    자동 규칙이 낸 신호를 기록한 개인 사이트입니다. **투자 자문이 아니며**, 매매 판단과 책임은 본인에게 있습니다.
    수치는 yfinance 기준이며 늦거나 틀릴 수 있습니다.

