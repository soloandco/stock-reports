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
| [**LH**](../snapshots/LH-2026-12-24.md) Labcorp | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $308.65 | $379.80 | 🟢 +23.1% | +4.9R | -22.5% | +0.2% | 79일 | <span class="js-shares" data-ticker="LH">—</span> | <span class="js-pnl" data-ticker="LH">—</span> |
| [**ADP**](../snapshots/ADP-2026-12-24.md) Automatic Data Processing | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $260.26 | $312.50 | 🟢 +20.1% | +4.4R | -20.5% | +2.3% | 79일 | <span class="js-shares" data-ticker="ADP">—</span> | <span class="js-pnl" data-ticker="ADP">—</span> |
| [**KO**](../snapshots/KO-2026-12-24.md) Coca-Cola | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 06-30 | $82.65 | $93.57 | 🟢 +13.2% | +3.6R | -15.0% | +4.7% | 관측 177일 | <span class="js-shares" data-ticker="KO">—</span> | <span class="js-pnl" data-ticker="KO">—</span> |
| [**XLV**](../snapshots/XLV-2026-12-24.md) 헬스케어 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 09-11 | $165.36 | $179.76 | 🟢 +8.7% | +2.8R | -10.9% | +6.3% | 103일 | <span class="js-shares" data-ticker="XLV">—</span> | <span class="js-pnl" data-ticker="XLV">—</span> |
| [**SKWD**](../snapshots/SKWD-2026-12-24.md) Skyward Specialty Insurance | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-02 | $55.01 | $63.12 | 🟢 +14.7% | +2.5R | -17.9% | +12.5% | 82일 | <span class="js-shares" data-ticker="SKWD">—</span> | <span class="js-pnl" data-ticker="SKWD">—</span> |
| [**BR**](../snapshots/BR-2026-12-24.md) Broadridge Financial Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-04 | $180.62 | $197.04 | 🟢 +9.1% | +1.7R | -13.1% | +15.7% | 19일 | <span class="js-shares" data-ticker="BR">—</span> | <span class="js-pnl" data-ticker="BR">—</span> |
| [**AAPL**](../snapshots/AAPL-2026-12-24.md) Apple | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 07-13 | $318.73 | $342.43 | 🟢 +7.4% | +1.5R | -11.5% | +16.0% | 관측 164일 | <span class="js-shares" data-ticker="AAPL">—</span> | <span class="js-pnl" data-ticker="AAPL">—</span> |
| [**SJM**](../snapshots/SJM-2026-12-24.md) J M Smucker | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-08 | $119.45 | $127.76 | 🟢 +7.0% | +1.4R | -11.1% | +16.3% | 76일 | <span class="js-shares" data-ticker="SJM">—</span> | <span class="js-pnl" data-ticker="SJM">—</span> |
| [**HUM**](../snapshots/HUM-2026-12-24.md) Humana | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $404.07 | $434.67 | 🟢 +7.6% | +1.1R | -13.4% | +25.0% | 79일 | <span class="js-shares" data-ticker="HUM">—</span> | <span class="js-pnl" data-ticker="HUM">—</span> |
| [**ICE**](../snapshots/ICE-2026-12-24.md) Intercontinental Exchange | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-09 | $174.05 | $180.22 | 🟢 +3.5% | +0.8R | -7.9% | +18.8% | 44일 | <span class="js-shares" data-ticker="ICE">—</span> | <span class="js-pnl" data-ticker="ICE">—</span> |
| [**RTX**](../snapshots/RTX-2026-12-24.md) RTX | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $203.16 | $209.33 | 🟢 +3.0% | +0.7R | -7.3% | +19.0% | 16일 | <span class="js-shares" data-ticker="RTX">—</span> | <span class="js-pnl" data-ticker="RTX">—</span> |
| [**REGN**](../snapshots/REGN-2026-12-24.md) Regeneron Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-15 | $1,010.46 | $1,043.34 | 🟢 +3.3% | +0.6R | -8.5% | +23.4% | 8일 | <span class="js-shares" data-ticker="REGN">—</span> | <span class="js-pnl" data-ticker="REGN">—</span> |
| [**GEN**](../snapshots/GEN-2026-12-24.md) Gen Digital | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-11 | $31.32 | $32.23 | 🟢 +2.9% | +0.4R | -9.7% | +31.4% | 12일 | <span class="js-shares" data-ticker="GEN">—</span> | <span class="js-pnl" data-ticker="GEN">—</span> |
| [**OMC**](../snapshots/OMC-2026-12-24.md) Omnicom Group | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-04 | $87.51 | $89.53 | 🟢 +2.3% | +0.4R | -7.8% | +25.6% | 49일 | <span class="js-shares" data-ticker="OMC">—</span> | <span class="js-pnl" data-ticker="OMC">—</span> |
| [**DE**](../snapshots/DE-2026-12-24.md) Deere | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-22 | $630.64 | $637.94 | 🟢 +1.2% | +0.2R | -7.0% | +28.1% | 1일 | <span class="js-shares" data-ticker="DE">—</span> | <span class="js-pnl" data-ticker="DE">—</span> |
| [**ZBRA**](../snapshots/ZBRA-2026-12-24.md) Zebra Technologies | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-17 | $323.18 | $324.69 | 🟢 +0.5% | +0.1R | -7.9% | +36.8% | 6일 | <span class="js-shares" data-ticker="ZBRA">—</span> | <span class="js-pnl" data-ticker="ZBRA">—</span> |
| [**XLE**](../snapshots/XLE-2026-12-24.md) 에너지 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-22 | $61.44 | $61.53 | 🟢 +0.2% | +0.0R | -4.5% | +21.8% | 1일 | <span class="js-shares" data-ticker="XLE">—</span> | <span class="js-pnl" data-ticker="XLE">—</span> |
| [**ED**](../snapshots/ED-2026-12-24.md) Consolidated Edison | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-23 | $116.58 | $116.58 | ⚪ +0.0% | +0.0R | -3.4% | +17.0% | 0일 | <span class="js-shares" data-ticker="ED">—</span> | <span class="js-pnl" data-ticker="ED">—</span> |
| [**NSC**](../snapshots/NSC-2026-12-24.md) Norfolk Southern | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-23 | $329.99 | $329.99 | ⚪ +0.0% | +0.0R | -4.2% | +20.8% | 0일 | <span class="js-shares" data-ticker="NSC">—</span> | <span class="js-pnl" data-ticker="NSC">—</span> |
| [**HSIC**](../snapshots/HSIC-2026-12-24.md) Henry Schein | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-21 | $86.10 | $85.94 | 🔴 -0.2% | -0.0R | -5.0% | +26.2% | 2일 | <span class="js-shares" data-ticker="HSIC">—</span> | <span class="js-pnl" data-ticker="HSIC">—</span> |
| [**PYPL**](../snapshots/PYPL-2026-12-24.md) PayPal | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-29 | $56.95 | $56.42 | 🔴 -0.9% | -0.2R | -4.2% | +26.5% | 55일 | <span class="js-shares" data-ticker="PYPL">—</span> | <span class="js-pnl" data-ticker="PYPL">—</span> |
| [**DLTR**](../snapshots/DLTR-2026-12-24.md) Dollar Tree | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $150.17 | $148.06 | 🔴 -1.4% | -0.2R | -6.2% | +39.6% | 16일 | <span class="js-shares" data-ticker="DLTR">—</span> | <span class="js-pnl" data-ticker="DLTR">—</span> |
| [**VRTX**](../snapshots/VRTX-2026-12-24.md) Vertex Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-23 | $538.54 | $522.31 | 🔴 -3.0% | -0.5R | -2.9% | +33.1% | 30일 | <span class="js-shares" data-ticker="VRTX">—</span> | <span class="js-pnl" data-ticker="VRTX">—</span> |
| [**PSA**](../snapshots/PSA-2026-12-24.md) Public Storage | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-02 | $333.24 | $325.66 | 🔴 -2.3% | -0.6R | -1.8% | +23.1% | 51일 | <span class="js-shares" data-ticker="PSA">—</span> | <span class="js-pnl" data-ticker="PSA">—</span> |
| [**ALLE**](../snapshots/ALLE-2026-12-24.md) Allegion | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-17 | $186.75 | $180.92 | 🔴 -3.1% | -0.7R | -1.6% | +27.5% | 36일 | <span class="js-shares" data-ticker="ALLE">—</span> | <span class="js-pnl" data-ticker="ALLE">—</span> |
| [**SWKS**](../snapshots/SWKS-2026-12-24.md) Skyworks Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $83.91 | $78.12 | 🔴 -6.9% | -0.7R | -3.6% | +62.4% | 79일 | <span class="js-shares" data-ticker="SWKS">—</span> | <span class="js-pnl" data-ticker="SWKS">—</span> |
| [**NDSN**](../snapshots/NDSN-2026-12-24.md) Nordson | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $334.43 | $324.53 | 🔴 -3.0% | -0.8R | -0.8% | +22.1% | 79일 | <span class="js-shares" data-ticker="NDSN">—</span> | <span class="js-pnl" data-ticker="NDSN">—</span> |
| [**DOCU**](../snapshots/DOCU-2026-12-24.md) DocuSign | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-23 | $85.27 | $79.55 | 🔴 -6.7% | -1.0R | +0.2% | +42.3% | 61일 | <span class="js-shares" data-ticker="DOCU">—</span> | <span class="js-pnl" data-ticker="DOCU">—</span> |
| [**PSX**](../snapshots/PSX-2026-12-24.md) Phillips 66 | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $269.72 | $251.83 | 🔴 -6.6% | -1.1R | +0.4% | +40.5% | 79일 | <span class="js-shares" data-ticker="PSX">—</span> | <span class="js-pnl" data-ticker="PSX">—</span> |
| [**LLY**](../snapshots/LLY-2026-12-24.md) Eli Lilly | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-16 | $1,431.67 | $1,329.13 | 🔴 -7.2% | -1.2R | +1.2% | +40.2% | 37일 | <span class="js-shares" data-ticker="LLY">—</span> | <span class="js-pnl" data-ticker="LLY">—</span> |
| [**BBY**](../snapshots/BBY-2026-12-24.md) Best Buy | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $104.10 | $92.45 | 🔴 -11.2% | -1.6R | +4.5% | +53.2% | 43일 | <span class="js-shares" data-ticker="BBY">—</span> | <span class="js-pnl" data-ticker="BBY">—</span> |

**합계** 31포지션 · 평균 +0.6R · 양의 R 17/31

<script type="application/json" id="pos-data">
[{"ticker": "LH", "entry": 308.6499938964844, "stop": 294.24045744138505, "current": 379.79998779296875, "r": 4.937701786465547}, {"ticker": "ADP", "entry": 260.260009765625, "stop": 248.3662021038046, "current": 312.5, "r": 4.392200691294803}, {"ticker": "KO", "entry": 82.6500015258789, "stop": 79.58074854770946, "current": 93.56999969482422, "r": 3.557868395539747}, {"ticker": "XLV", "entry": 165.36000061035156, "stop": 160.2250376804351, "current": 179.75999450683594, "r": 2.8043033792102996}, {"ticker": "SKWD", "entry": 55.0099983215332, "stop": 51.816288771641226, "current": 63.119998931884766, "r": 2.539366991161069}, {"ticker": "BR", "entry": 180.6199951171875, "stop": 171.1653762959205, "current": 197.0399932861328, "r": 1.7367170987380862}, {"ticker": "AAPL", "entry": 318.7300109863281, "stop": 303.02416303776556, "current": 342.42999267578125, "r": 1.508990903711264}, {"ticker": "SJM", "entry": 119.44999694824219, "stop": 113.63428139942769, "current": 127.76000213623047, "r": 1.428887833016908}, {"ticker": "HUM", "entry": 404.07000732421875, "stop": 376.2195775037673, "current": 434.6700134277344, "r": 1.0987265295649078}, {"ticker": "ICE", "entry": 174.0500030517578, "stop": 166.04758127805644, "current": 180.22000122070312, "r": 0.7710163677228293}, {"ticker": "RTX", "entry": 203.16000366210938, "stop": 193.9815594859226, "current": 209.3300018310547, "r": 0.6722270191448347}, {"ticker": "REGN", "entry": 1010.4600219726562, "stop": 955.0830802562684, "current": 1043.3399658203125, "r": 0.5937479179700893}, {"ticker": "GEN", "entry": 31.31999969482422, "stop": 29.110954858905366, "current": 32.22999954223633, "r": 0.4119426788517829}, {"ticker": "OMC", "entry": 87.51000213623047, "stop": 82.52298586621299, "current": 89.52999877929688, "r": 0.40505114354867083}, {"ticker": "DE", "entry": 630.6400146484375, "stop": 593.2892846483599, "current": 637.9400024414062, "r": 0.19544431375112548}, {"ticker": "ZBRA", "entry": 323.17999267578125, "stop": 299.00830993316214, "current": 324.69000244140625, "r": 0.06247019629140572}, {"ticker": "XLE", "entry": 61.435001373291016, "stop": 58.73803212344134, "current": 61.529998779296875, "r": 0.03522376312268094}, {"ticker": "ED", "entry": 116.58000183105469, "stop": 112.6053608372066, "current": 116.58000183105469, "r": 0.0}, {"ticker": "NSC", "entry": 329.989990234375, "stop": 316.23726617391543, "current": 329.989990234375, "r": 0.0}, {"ticker": "HSIC", "entry": 86.0999984741211, "stop": 81.63234226536974, "current": 85.94000244140625, "r": -0.03581207354349239}, {"ticker": "PYPL", "entry": 56.95000076293945, "stop": 54.0682841670979, "current": 56.41999816894531, "r": -0.1839190553154874}, {"ticker": "DLTR", "entry": 150.1699981689453, "stop": 138.8612122009374, "current": 148.05999755859375, "r": -0.18658064767700658}, {"ticker": "VRTX", "entry": 538.5399780273438, "stop": 507.2052884557284, "current": 522.3099975585938, "r": -0.5179556807689581}, {"ticker": "PSA", "entry": 333.239990234375, "stop": 319.71498797053954, "current": 325.6600036621094, "r": -0.5604425363043207}, {"ticker": "ALLE", "entry": 186.75, "stop": 177.97017673221018, "current": 180.91600036621094, "r": -0.6644780260204117}, {"ticker": "SWKS", "entry": 83.91000366210938, "stop": 75.31621799170047, "current": 78.12000274658203, "r": -0.6737427645495198}, {"ticker": "NDSN", "entry": 334.42999267578125, "stop": 322.0358625562242, "current": 324.5299987792969, "r": -0.7987647217663846}, {"ticker": "DOCU", "entry": 85.2699966430664, "stop": 79.68353783727808, "current": 79.55000305175781, "r": -1.0239032972698032}, {"ticker": "PSX", "entry": 269.7200012207031, "stop": 252.91199946436447, "current": 251.8300018310547, "r": -1.0643739600337523}, {"ticker": "LLY", "entry": 1431.6700439453125, "stop": 1345.3723470477985, "current": 1329.1300048828125, "r": -1.1882129274466637}, {"ticker": "BBY", "entry": 104.09500122070312, "stop": 96.58620672795256, "current": 92.44999694824219, "r": -1.5508487126267354}]
</script>

!!! warning "투자 유의 / Disclaimer"
    자동 규칙이 낸 신호를 기록한 개인 사이트입니다. **투자 자문이 아니며**, 매매 판단과 책임은 본인에게 있습니다.
    수치는 yfinance 기준이며 늦거나 틀릴 수 있습니다.

