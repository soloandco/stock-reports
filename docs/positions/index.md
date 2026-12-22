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
| [**LH**](../snapshots/LH-2026-12-23.md) Labcorp | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $308.65 | $379.00 | 🟢 +22.8% | +4.9R | -22.4% | +0.4% | 78일 | <span class="js-shares" data-ticker="LH">—</span> | <span class="js-pnl" data-ticker="LH">—</span> |
| [**ADP**](../snapshots/ADP-2026-12-23.md) Automatic Data Processing | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $260.26 | $312.36 | 🟢 +20.0% | +4.4R | -20.5% | +2.4% | 78일 | <span class="js-shares" data-ticker="ADP">—</span> | <span class="js-pnl" data-ticker="ADP">—</span> |
| [**KO**](../snapshots/KO-2026-12-23.md) Coca-Cola | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 06-30 | $82.65 | $93.29 | 🟢 +12.9% | +3.5R | -14.7% | +5.0% | 관측 176일 | <span class="js-shares" data-ticker="KO">—</span> | <span class="js-pnl" data-ticker="KO">—</span> |
| [**SKWD**](../snapshots/SKWD-2026-12-23.md) Skyward Specialty Insurance | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-02 | $55.01 | $63.29 | 🟢 +15.1% | +2.6R | -18.1% | +12.1% | 81일 | <span class="js-shares" data-ticker="SKWD">—</span> | <span class="js-pnl" data-ticker="SKWD">—</span> |
| [**XLV**](../snapshots/XLV-2026-12-23.md) 헬스케어 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 09-11 | $165.36 | $178.56 | 🟢 +8.0% | +2.6R | -10.3% | +7.0% | 102일 | <span class="js-shares" data-ticker="XLV">—</span> | <span class="js-pnl" data-ticker="XLV">—</span> |
| [**PLTR**](../snapshots/PLTR-2026-12-23.md) Palantir | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-24 | $161.18 | $205.75 | 🟢 +27.7% | +2.4R | -30.5% | +22.6% | 28일 | <span class="js-shares" data-ticker="PLTR">—</span> | <span class="js-pnl" data-ticker="PLTR">—</span> |
| [**BR**](../snapshots/BR-2026-12-23.md) Broadridge Financial Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-04 | $180.62 | $196.68 | 🟢 +8.9% | +1.7R | -13.0% | +15.9% | 18일 | <span class="js-shares" data-ticker="BR">—</span> | <span class="js-pnl" data-ticker="BR">—</span> |
| [**AAPL**](../snapshots/AAPL-2026-12-23.md) Apple | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 07-13 | $318.73 | $341.54 | 🟢 +7.2% | +1.5R | -11.3% | +16.3% | 관측 163일 | <span class="js-shares" data-ticker="AAPL">—</span> | <span class="js-pnl" data-ticker="AAPL">—</span> |
| [**SJM**](../snapshots/SJM-2026-12-23.md) J M Smucker | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-08 | $119.45 | $125.93 | 🟢 +5.4% | +1.1R | -9.8% | +17.9% | 75일 | <span class="js-shares" data-ticker="SJM">—</span> | <span class="js-pnl" data-ticker="SJM">—</span> |
| [**HUM**](../snapshots/HUM-2026-12-23.md) Humana | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $404.07 | $422.46 | 🟢 +4.6% | +0.7R | -10.9% | +28.6% | 78일 | <span class="js-shares" data-ticker="HUM">—</span> | <span class="js-pnl" data-ticker="HUM">—</span> |
| [**ICE**](../snapshots/ICE-2026-12-23.md) Intercontinental Exchange | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-09 | $174.05 | $178.87 | 🟢 +2.8% | +0.6R | -7.2% | +19.7% | 43일 | <span class="js-shares" data-ticker="ICE">—</span> | <span class="js-pnl" data-ticker="ICE">—</span> |
| [**GEN**](../snapshots/GEN-2026-12-23.md) Gen Digital | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-11 | $31.32 | $32.49 | 🟢 +3.7% | +0.5R | -10.4% | +30.4% | 11일 | <span class="js-shares" data-ticker="GEN">—</span> | <span class="js-pnl" data-ticker="GEN">—</span> |
| [**RTX**](../snapshots/RTX-2026-12-23.md) RTX | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $203.16 | $206.80 | 🟢 +1.8% | +0.4R | -6.2% | +20.4% | 15일 | <span class="js-shares" data-ticker="RTX">—</span> | <span class="js-pnl" data-ticker="RTX">—</span> |
| [**REGN**](../snapshots/REGN-2026-12-23.md) Regeneron Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-15 | $1,010.46 | $1,032.19 | 🟢 +2.2% | +0.4R | -7.5% | +24.7% | 7일 | <span class="js-shares" data-ticker="REGN">—</span> | <span class="js-pnl" data-ticker="REGN">—</span> |
| [**OMC**](../snapshots/OMC-2026-12-23.md) Omnicom Group | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-04 | $87.51 | $89.06 | 🟢 +1.8% | +0.3R | -7.3% | +26.3% | 48일 | <span class="js-shares" data-ticker="OMC">—</span> | <span class="js-pnl" data-ticker="OMC">—</span> |
| [**DE**](../snapshots/DE-2026-12-23.md) Deere | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-22 | $630.64 | $630.64 | ⚪ +0.0% | +0.0R | -5.9% | +29.6% | 0일 | <span class="js-shares" data-ticker="DE">—</span> | <span class="js-pnl" data-ticker="DE">—</span> |
| [**XLE**](../snapshots/XLE-2026-12-23.md) 에너지 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-22 | $61.44 | $61.44 | ⚪ +0.0% | +0.0R | -4.4% | +21.9% | 0일 | <span class="js-shares" data-ticker="XLE">—</span> | <span class="js-pnl" data-ticker="XLE">—</span> |
| [**ZBRA**](../snapshots/ZBRA-2026-12-23.md) Zebra Technologies | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-17 | $323.18 | $322.39 | 🔴 -0.2% | -0.0R | -7.3% | +37.7% | 5일 | <span class="js-shares" data-ticker="ZBRA">—</span> | <span class="js-pnl" data-ticker="ZBRA">—</span> |
| [**HSIC**](../snapshots/HSIC-2026-12-23.md) Henry Schein | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-21 | $86.10 | $85.71 | 🔴 -0.5% | -0.1R | -4.8% | +26.5% | 1일 | <span class="js-shares" data-ticker="HSIC">—</span> | <span class="js-pnl" data-ticker="HSIC">—</span> |
| [**DLTR**](../snapshots/DLTR-2026-12-23.md) Dollar Tree | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $150.17 | $147.02 | 🔴 -2.1% | -0.3R | -5.5% | +40.6% | 15일 | <span class="js-shares" data-ticker="DLTR">—</span> | <span class="js-pnl" data-ticker="DLTR">—</span> |
| [**PYPL**](../snapshots/PYPL-2026-12-23.md) PayPal | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-29 | $56.95 | $55.62 | 🔴 -2.3% | -0.5R | -2.8% | +28.3% | 54일 | <span class="js-shares" data-ticker="PYPL">—</span> | <span class="js-pnl" data-ticker="PYPL">—</span> |
| [**SWKS**](../snapshots/SWKS-2026-12-23.md) Skyworks Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $83.91 | $78.83 | 🔴 -6.1% | -0.6R | -4.5% | +61.0% | 78일 | <span class="js-shares" data-ticker="SWKS">—</span> | <span class="js-pnl" data-ticker="SWKS">—</span> |
| [**NDSN**](../snapshots/NDSN-2026-12-23.md) Nordson | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $334.43 | $326.32 | 🔴 -2.4% | -0.7R | -1.3% | +21.5% | 78일 | <span class="js-shares" data-ticker="NDSN">—</span> | <span class="js-pnl" data-ticker="NDSN">—</span> |
| [**VRTX**](../snapshots/VRTX-2026-12-23.md) Vertex Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-23 | $538.54 | $517.44 | 🔴 -3.9% | -0.7R | -2.0% | +34.4% | 29일 | <span class="js-shares" data-ticker="VRTX">—</span> | <span class="js-pnl" data-ticker="VRTX">—</span> |
| [**ALLE**](../snapshots/ALLE-2026-12-23.md) Allegion | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-17 | $186.75 | $180.62 | 🔴 -3.3% | -0.7R | -1.5% | +27.7% | 35일 | <span class="js-shares" data-ticker="ALLE">—</span> | <span class="js-pnl" data-ticker="ALLE">—</span> |
| [**PSA**](../snapshots/PSA-2026-12-23.md) Public Storage | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-02 | $333.24 | $323.20 | 🔴 -3.0% | -0.7R | -1.1% | +24.0% | 50일 | <span class="js-shares" data-ticker="PSA">—</span> | <span class="js-pnl" data-ticker="PSA">—</span> |
| [**DOCU**](../snapshots/DOCU-2026-12-23.md) DocuSign | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-23 | $85.27 | $80.69 | 🔴 -5.4% | -0.8R | -1.2% | +40.3% | 60일 | <span class="js-shares" data-ticker="DOCU">—</span> | <span class="js-pnl" data-ticker="DOCU">—</span> |
| [**PSX**](../snapshots/PSX-2026-12-23.md) Phillips 66 | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $269.72 | $251.29 | 🔴 -6.8% | -1.1R | +0.6% | +40.8% | 78일 | <span class="js-shares" data-ticker="PSX">—</span> | <span class="js-pnl" data-ticker="PSX">—</span> |
| [**LLY**](../snapshots/LLY-2026-12-23.md) Eli Lilly | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-16 | $1,431.67 | $1,321.91 | 🔴 -7.7% | -1.3R | +1.8% | +40.9% | 36일 | <span class="js-shares" data-ticker="LLY">—</span> | <span class="js-pnl" data-ticker="LLY">—</span> |
| [**BBY**](../snapshots/BBY-2026-12-23.md) Best Buy | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $104.10 | $92.53 | 🔴 -11.1% | -1.5R | +4.4% | +53.1% | 42일 | <span class="js-shares" data-ticker="BBY">—</span> | <span class="js-pnl" data-ticker="BBY">—</span> |

**합계** 30포지션 · 평균 +0.6R · 양의 R 15/30

<script type="application/json" id="pos-data">
[{"ticker": "LH", "entry": 308.6499938964844, "stop": 294.24045744138505, "current": 379.0, "r": 4.882183845589271}, {"ticker": "ADP", "entry": 260.260009765625, "stop": 248.3662021038046, "current": 312.3599853515625, "r": 4.38042862868722}, {"ticker": "KO", "entry": 82.6500015258789, "stop": 79.58074854770946, "current": 93.29000091552734, "r": 3.4666413832053413}, {"ticker": "SKWD", "entry": 55.0099983215332, "stop": 51.816288771641226, "current": 63.290000915527344, "r": 2.5925972492627576}, {"ticker": "XLV", "entry": 165.36000061035156, "stop": 160.2250376804351, "current": 178.55999755859375, "r": 2.5706119262007823}, {"ticker": "PLTR", "entry": 161.17999267578125, "stop": 142.97678821615244, "current": 205.75, "r": 2.448470401080558}, {"ticker": "BR", "entry": 180.6199951171875, "stop": 171.1653762959205, "current": 196.67999267578125, "r": 1.6986404065776592}, {"ticker": "AAPL", "entry": 318.7300109863281, "stop": 303.02416303776556, "current": 341.5400085449219, "r": 1.4523251233106058}, {"ticker": "SJM", "entry": 119.44999694824219, "stop": 113.63428139942769, "current": 125.93000030517578, "r": 1.1142228849646043}, {"ticker": "HUM", "entry": 404.07000732421875, "stop": 376.2195775037673, "current": 422.4599914550781, "r": 0.6603123991054184}, {"ticker": "ICE", "entry": 174.0500030517578, "stop": 166.04758127805644, "current": 178.86500549316406, "r": 0.6016931595920069}, {"ticker": "GEN", "entry": 31.31999969482422, "stop": 29.110954858905366, "current": 32.4900016784668, "r": 0.5296415738686967}, {"ticker": "RTX", "entry": 203.16000366210938, "stop": 193.9815594859226, "current": 206.80499267578125, "r": 0.3971249313831091}, {"ticker": "REGN", "entry": 1010.4600219726562, "stop": 955.0830802562684, "current": 1032.18994140625, "r": 0.3924001355091657}, {"ticker": "OMC", "entry": 87.51000213623047, "stop": 82.52298586621299, "current": 89.05999755859375, "r": 0.31080616914808046}, {"ticker": "DE", "entry": 630.6400146484375, "stop": 593.2892846483599, "current": 630.6400146484375, "r": 0.0}, {"ticker": "XLE", "entry": 61.435001373291016, "stop": 58.73803212344134, "current": 61.435001373291016, "r": 0.0}, {"ticker": "ZBRA", "entry": 323.17999267578125, "stop": 299.00830993316214, "current": 322.3900146484375, "r": -0.03268196243329281}, {"ticker": "HSIC", "entry": 86.0999984741211, "stop": 81.63234226536974, "current": 85.70999908447266, "r": -0.08729395715017138}, {"ticker": "DLTR", "entry": 150.1699981689453, "stop": 138.8612122009374, "current": 147.02000427246094, "r": -0.278543948518928}, {"ticker": "PYPL", "entry": 56.95000076293945, "stop": 54.0682841670979, "current": 55.6150016784668, "r": -0.46326522406787685}, {"ticker": "SWKS", "entry": 83.91000366210938, "stop": 75.31621799170047, "current": 78.83000183105469, "r": -0.5911250321900305}, {"ticker": "NDSN", "entry": 334.42999267578125, "stop": 322.0358625562242, "current": 326.31500244140625, "r": -0.6547446376708689}, {"ticker": "VRTX", "entry": 538.5399780273438, "stop": 507.2052884557284, "current": 517.4400024414062, "r": -0.6733743296774511}, {"ticker": "ALLE", "entry": 186.75, "stop": 177.97017673221018, "current": 180.6199951171875, "r": -0.6981922865465182}, {"ticker": "PSA", "entry": 333.239990234375, "stop": 319.71498797053954, "current": 323.20001220703125, "r": -0.7423272714851719}, {"ticker": "DOCU", "entry": 85.2699966430664, "stop": 79.68353783727808, "current": 80.69000244140625, "r": -0.8198385347287738}, {"ticker": "PSX", "entry": 269.7200012207031, "stop": 252.91199946436447, "current": 251.28500366210938, "r": -1.0967988834033482}, {"ticker": "LLY", "entry": 1431.6700439453125, "stop": 1345.3723470477985, "current": 1321.9100341796875, "r": -1.2718764661352957}, {"ticker": "BBY", "entry": 104.09500122070312, "stop": 96.58620672795256, "current": 92.52999877929688, "r": -1.5401942951790444}]
</script>

!!! warning "투자 유의 / Disclaimer"
    자동 규칙이 낸 신호를 기록한 개인 사이트입니다. **투자 자문이 아니며**, 매매 판단과 책임은 본인에게 있습니다.
    수치는 yfinance 기준이며 늦거나 틀릴 수 있습니다.

