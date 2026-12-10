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
| [**LH**](../snapshots/LH-2026-12-11.md) Labcorp | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $308.65 | $378.06 | 🟢 +22.5% | +4.8R | -22.2% | +0.7% | 66일 | <span class="js-shares" data-ticker="LH">—</span> | <span class="js-pnl" data-ticker="LH">—</span> |
| [**ADP**](../snapshots/ADP-2026-12-11.md) Automatic Data Processing | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $260.26 | $316.38 | 🟢 +21.6% | +4.7R | -21.5% | +1.1% | 66일 | <span class="js-shares" data-ticker="ADP">—</span> | <span class="js-pnl" data-ticker="ADP">—</span> |
| [**KO**](../snapshots/KO-2026-12-11.md) Coca-Cola | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 06-30 | $82.65 | $95.17 | 🟢 +15.1% | +4.1R | -16.4% | +3.0% | 관측 164일 | <span class="js-shares" data-ticker="KO">—</span> | <span class="js-pnl" data-ticker="KO">—</span> |
| [**XLV**](../snapshots/XLV-2026-12-11.md) 헬스케어 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 09-11 | $165.36 | $179.64 | 🟢 +8.6% | +2.8R | -10.8% | +6.3% | 90일 | <span class="js-shares" data-ticker="XLV">—</span> | <span class="js-pnl" data-ticker="XLV">—</span> |
| [**SKWD**](../snapshots/SKWD-2026-12-11.md) Skyward Specialty Insurance | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-02 | $55.01 | $62.59 | 🟢 +13.8% | +2.4R | -17.2% | +13.4% | 69일 | <span class="js-shares" data-ticker="SKWD">—</span> | <span class="js-pnl" data-ticker="SKWD">—</span> |
| [**SJM**](../snapshots/SJM-2026-12-11.md) J M Smucker | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-08 | $119.45 | $132.10 | 🟢 +10.6% | +2.2R | -14.0% | +12.4% | 63일 | <span class="js-shares" data-ticker="SJM">—</span> | <span class="js-pnl" data-ticker="SJM">—</span> |
| [**BR**](../snapshots/BR-2026-12-11.md) Broadridge Financial Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-04 | $180.62 | $194.57 | 🟢 +7.7% | +1.5R | -12.0% | +17.1% | 6일 | <span class="js-shares" data-ticker="BR">—</span> | <span class="js-pnl" data-ticker="BR">—</span> |
| [**AAPL**](../snapshots/AAPL-2026-12-11.md) Apple | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 07-13 | $318.73 | $341.43 | 🟢 +7.1% | +1.4R | -11.2% | +16.4% | 관측 151일 | <span class="js-shares" data-ticker="AAPL">—</span> | <span class="js-pnl" data-ticker="AAPL">—</span> |
| [**PLTR**](../snapshots/PLTR-2026-12-11.md) Palantir | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-24 | $161.18 | $180.87 | 🟢 +12.2% | +1.1R | -21.0% | +39.4% | 16일 | <span class="js-shares" data-ticker="PLTR">—</span> | <span class="js-pnl" data-ticker="PLTR">—</span> |
| [**CB**](../snapshots/CB-2026-12-11.md) Chubb | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-21 | $354.95 | $366.38 | 🟢 +3.2% | +1.0R | -6.3% | +12.6% | 50일 | <span class="js-shares" data-ticker="CB">—</span> | <span class="js-pnl" data-ticker="CB">—</span> |
| [**ICE**](../snapshots/ICE-2026-12-11.md) Intercontinental Exchange | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-09 | $174.05 | $181.07 | 🟢 +4.0% | +0.9R | -8.3% | +18.2% | 31일 | <span class="js-shares" data-ticker="ICE">—</span> | <span class="js-pnl" data-ticker="ICE">—</span> |
| [**OMC**](../snapshots/OMC-2026-12-11.md) Omnicom Group | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-04 | $87.51 | $91.82 | 🟢 +4.9% | +0.9R | -10.1% | +22.5% | 36일 | <span class="js-shares" data-ticker="OMC">—</span> | <span class="js-pnl" data-ticker="OMC">—</span> |
| [**HUM**](../snapshots/HUM-2026-12-11.md) Humana | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $404.07 | $424.95 | 🟢 +5.2% | +0.7R | -11.5% | +27.9% | 66일 | <span class="js-shares" data-ticker="HUM">—</span> | <span class="js-pnl" data-ticker="HUM">—</span> |
| [**CSCO**](../snapshots/CSCO-2026-12-11.md) Cisco Systems | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $110.64 | $116.08 | 🟢 +4.9% | +0.7R | -11.5% | +29.2% | 3일 | <span class="js-shares" data-ticker="CSCO">—</span> | <span class="js-pnl" data-ticker="CSCO">—</span> |
| [**XLE**](../snapshots/XLE-2026-12-11.md) 에너지 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-24 | $60.43 | $61.79 | 🟢 +2.3% | +0.5R | -7.0% | +21.9% | 16일 | <span class="js-shares" data-ticker="XLE">—</span> | <span class="js-pnl" data-ticker="XLE">—</span> |
| [**RTX**](../snapshots/RTX-2026-12-11.md) RTX | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $203.16 | $204.70 | 🟢 +0.8% | +0.2R | -5.2% | +21.7% | 3일 | <span class="js-shares" data-ticker="RTX">—</span> | <span class="js-pnl" data-ticker="RTX">—</span> |
| [**CINF**](../snapshots/CINF-2026-12-11.md) Cincinnati Financial | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-30 | $181.19 | $180.66 | 🔴 -0.3% | -0.1R | -3.3% | +18.4% | 41일 | <span class="js-shares" data-ticker="CINF">—</span> | <span class="js-pnl" data-ticker="CINF">—</span> |
| [**ED**](../snapshots/ED-2026-12-11.md) Consolidated Edison | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $119.28 | $118.79 | 🔴 -0.4% | -0.1R | -3.3% | +19.0% | 30일 | <span class="js-shares" data-ticker="ED">—</span> | <span class="js-pnl" data-ticker="ED">—</span> |
| [**DE**](../snapshots/DE-2026-12-11.md) Deere | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-25 | $641.02 | $634.60 | 🔴 -1.0% | -0.1R | -6.1% | +36.5% | 15일 | <span class="js-shares" data-ticker="DE">—</span> | <span class="js-pnl" data-ticker="DE">—</span> |
| [**PSA**](../snapshots/PSA-2026-12-11.md) Public Storage | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-02 | $333.24 | $330.49 | 🔴 -0.8% | -0.2R | -3.3% | +21.3% | 38일 | <span class="js-shares" data-ticker="PSA">—</span> | <span class="js-pnl" data-ticker="PSA">—</span> |
| [**BMY**](../snapshots/BMY-2026-12-11.md) Bristol Myers Squibb | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-24 | $62.03 | $61.01 | 🔴 -1.7% | -0.3R | -4.1% | +30.9% | 16일 | <span class="js-shares" data-ticker="BMY">—</span> | <span class="js-pnl" data-ticker="BMY">—</span> |
| [**DOCU**](../snapshots/DOCU-2026-12-11.md) DocuSign | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-23 | $85.27 | $83.27 | 🔴 -2.3% | -0.4R | -4.3% | +35.9% | 48일 | <span class="js-shares" data-ticker="DOCU">—</span> | <span class="js-pnl" data-ticker="DOCU">—</span> |
| [**ALLE**](../snapshots/ALLE-2026-12-11.md) Allegion | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-17 | $186.75 | $182.87 | 🔴 -2.1% | -0.4R | -2.7% | +26.1% | 23일 | <span class="js-shares" data-ticker="ALLE">—</span> | <span class="js-pnl" data-ticker="ALLE">—</span> |
| [**VRTX**](../snapshots/VRTX-2026-12-11.md) Vertex Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-23 | $538.54 | $524.58 | 🔴 -2.6% | -0.4R | -3.3% | +32.5% | 17일 | <span class="js-shares" data-ticker="VRTX">—</span> | <span class="js-pnl" data-ticker="VRTX">—</span> |
| [**DLTR**](../snapshots/DLTR-2026-12-11.md) Dollar Tree | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $150.17 | $144.59 | 🔴 -3.7% | -0.5R | -4.0% | +43.0% | 3일 | <span class="js-shares" data-ticker="DLTR">—</span> | <span class="js-pnl" data-ticker="DLTR">—</span> |
| [**BBY**](../snapshots/BBY-2026-12-11.md) Best Buy | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $104.10 | $99.17 | 🔴 -4.7% | -0.7R | -2.6% | +42.8% | 30일 | <span class="js-shares" data-ticker="BBY">—</span> | <span class="js-pnl" data-ticker="BBY">—</span> |
| [**LLY**](../snapshots/LLY-2026-12-11.md) Eli Lilly | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-16 | $1,431.67 | $1,369.78 | 🔴 -4.3% | -0.7R | -1.8% | +36.0% | 24일 | <span class="js-shares" data-ticker="LLY">—</span> | <span class="js-pnl" data-ticker="LLY">—</span> |
| [**PPG**](../snapshots/PPG-2026-12-11.md) PPG Industries | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-05 | $123.32 | $118.18 | 🔴 -4.2% | -0.7R | -1.6% | +34.2% | 35일 | <span class="js-shares" data-ticker="PPG">—</span> | <span class="js-pnl" data-ticker="PPG">—</span> |
| [**XLP**](../snapshots/XLP-2026-12-11.md) 필수소비재 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-04 | $91.96 | $89.91 | 🔴 -2.2% | -0.7R | -0.8% | +17.9% | 36일 | <span class="js-shares" data-ticker="XLP">—</span> | <span class="js-pnl" data-ticker="XLP">—</span> |
| [**PYPL**](../snapshots/PYPL-2026-12-11.md) PayPal | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-29 | $56.95 | $54.56 | 🔴 -4.2% | -0.8R | -0.9% | +30.8% | 42일 | <span class="js-shares" data-ticker="PYPL">—</span> | <span class="js-pnl" data-ticker="PYPL">—</span> |
| [**SWKS**](../snapshots/SWKS-2026-12-11.md) Skyworks Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $83.91 | $75.41 | 🔴 -10.1% | -1.0R | -0.1% | +68.3% | 66일 | <span class="js-shares" data-ticker="SWKS">—</span> | <span class="js-pnl" data-ticker="SWKS">—</span> |
| [**NDSN**](../snapshots/NDSN-2026-12-11.md) Nordson | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $334.43 | $317.29 | 🔴 -5.1% | -1.4R | +1.5% | +24.9% | 66일 | <span class="js-shares" data-ticker="NDSN">—</span> | <span class="js-pnl" data-ticker="NDSN">—</span> |
| [**PSX**](../snapshots/PSX-2026-12-11.md) Phillips 66 | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $269.72 | $246.02 | 🔴 -8.8% | -1.4R | +2.8% | +43.8% | 66일 | <span class="js-shares" data-ticker="PSX">—</span> | <span class="js-pnl" data-ticker="PSX">—</span> |

**합계** 33포지션 · 평균 +0.6R · 양의 R 16/33

<script type="application/json" id="pos-data">
[{"ticker": "LH", "entry": 308.6499938964844, "stop": 294.24045744138505, "current": 378.05999755859375, "r": 4.816949100229118}, {"ticker": "ADP", "entry": 260.260009765625, "stop": 248.3662021038046, "current": 316.3800048828125, "r": 4.718421275411651}, {"ticker": "KO", "entry": 82.6500015258789, "stop": 79.58074854770946, "current": 95.16999816894531, "r": 4.079167384414675}, {"ticker": "XLV", "entry": 165.36000061035156, "stop": 160.2250376804351, "current": 179.63999938964844, "r": 2.780935125373762}, {"ticker": "SKWD", "entry": 55.0099983215332, "stop": 51.816288771641226, "current": 62.59000015258789, "r": 2.3734161521704658}, {"ticker": "SJM", "entry": 119.44999694824219, "stop": 113.63428139942769, "current": 132.10000610351562, "r": 2.175142344754478}, {"ticker": "BR", "entry": 180.6199951171875, "stop": 171.1653762959205, "current": 194.57000732421875, "r": 1.4754706107931534}, {"ticker": "AAPL", "entry": 318.7300109863281, "stop": 303.02416303776556, "current": 341.42999267578125, "r": 1.4453203522532942}, {"ticker": "PLTR", "entry": 161.17999267578125, "stop": 142.97678821615244, "current": 180.8699951171875, "r": 1.081677815852416}, {"ticker": "CB", "entry": 354.95001220703125, "stop": 343.4057109171369, "current": 366.3800048828125, "r": 0.9900982648284515}, {"ticker": "ICE", "entry": 174.0500030517578, "stop": 166.04758127805644, "current": 181.07000732421875, "r": 0.8772349759832723}, {"ticker": "OMC", "entry": 87.51000213623047, "stop": 82.52298586621299, "current": 91.81999969482422, "r": 0.8642437331728707}, {"ticker": "HUM", "entry": 404.07000732421875, "stop": 376.2195775037673, "current": 424.95001220703125, "r": 0.7497193047799808}, {"ticker": "CSCO", "entry": 110.63999938964844, "stop": 102.78272363177024, "current": 116.08000183105469, "r": 0.6923522361999019}, {"ticker": "XLE", "entry": 60.43000030517578, "stop": 57.45447045257387, "current": 61.790000915527344, "r": 0.45706165883777966}, {"ticker": "RTX", "entry": 203.16000366210938, "stop": 193.9815594859226, "current": 204.6999969482422, "r": 0.16778369586081718}, {"ticker": "CINF", "entry": 181.19000244140625, "stop": 174.6644377047669, "current": 180.66000366210938, "r": -0.08121883709482941}, {"ticker": "ED", "entry": 119.27999877929688, "stop": 114.85268919586858, "current": 118.79000091552734, "r": -0.1106762141964557}, {"ticker": "DE", "entry": 641.02001953125, "stop": 595.9747414979026, "current": 634.60498046875, "r": -0.14241313057832383}, {"ticker": "PSA", "entry": 333.239990234375, "stop": 319.71498797053954, "current": 330.489990234375, "r": -0.20332713787067025}, {"ticker": "BMY", "entry": 62.03499984741211, "stop": 58.476120218990886, "current": 61.005001068115234, "r": -0.2894165824186077}, {"ticker": "DOCU", "entry": 85.2699966430664, "stop": 79.68353783727808, "current": 83.2699966430664, "r": -0.35800854701152185}, {"ticker": "ALLE", "entry": 186.75, "stop": 177.97017673221018, "current": 182.8699951171875, "r": -0.44192289120977124}, {"ticker": "VRTX", "entry": 538.5399780273438, "stop": 507.2052884557284, "current": 524.5800170898438, "r": -0.44551138461399303}, {"ticker": "DLTR", "entry": 150.1699981689453, "stop": 138.8612122009374, "current": 144.58999633789062, "r": -0.4934218267849684}, {"ticker": "BBY", "entry": 104.09500122070312, "stop": 96.58620672795256, "current": 99.16999816894531, "r": -0.6558979682441304}, {"ticker": "LLY", "entry": 1431.6700439453125, "stop": 1345.3723470477985, "current": 1369.780029296875, "r": -0.7171687875046915}, {"ticker": "PPG", "entry": 123.31999969482422, "stop": 116.26603572274874, "current": 118.18000030517578, "r": -0.7286682225761498}, {"ticker": "XLP", "entry": 91.95999908447266, "stop": 89.1483521242496, "current": 89.91000366210938, "r": -0.7291084020735832}, {"ticker": "PYPL", "entry": 56.95000076293945, "stop": 54.0682841670979, "current": 54.560001373291016, "r": -0.8293665633523138}, {"ticker": "SWKS", "entry": 83.91000366210938, "stop": 75.31621799170047, "current": 75.41000366210938, "r": -0.9890868036502424}, {"ticker": "NDSN", "entry": 334.42999267578125, "stop": 322.0358625562242, "current": 317.2900085449219, "r": -1.3829114238371334}, {"ticker": "PSX", "entry": 269.7200012207031, "stop": 252.91199946436447, "current": 246.02499389648438, "r": -1.4097456478003316}]
</script>

!!! warning "투자 유의 / Disclaimer"
    자동 규칙이 낸 신호를 기록한 개인 사이트입니다. **투자 자문이 아니며**, 매매 판단과 책임은 본인에게 있습니다.
    수치는 yfinance 기준이며 늦거나 틀릴 수 있습니다.

