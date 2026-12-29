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
| [**LH**](../snapshots/LH-2026-12-30.md) Labcorp | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $308.65 | $383.97 | 🟢 +24.4% | +5.2R | -23.4% | -0.9% | 85일 | <span class="js-shares" data-ticker="LH">—</span> | <span class="js-pnl" data-ticker="LH">—</span> |
| [**ADP**](../snapshots/ADP-2026-12-30.md) Automatic Data Processing | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $260.26 | $321.36 | 🟢 +23.5% | +5.1R | -22.7% | -0.5% | 85일 | <span class="js-shares" data-ticker="ADP">—</span> | <span class="js-pnl" data-ticker="ADP">—</span> |
| [**KO**](../snapshots/KO-2026-12-30.md) Coca-Cola | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 06-30 | $82.65 | $94.71 | 🟢 +14.6% | +3.9R | -16.0% | +3.5% | 관측 183일 | <span class="js-shares" data-ticker="KO">—</span> | <span class="js-pnl" data-ticker="KO">—</span> |
| [**XLV**](../snapshots/XLV-2026-12-30.md) 헬스케어 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 09-11 | $165.36 | $181.71 | 🟢 +9.9% | +3.2R | -11.8% | +5.1% | 109일 | <span class="js-shares" data-ticker="XLV">—</span> | <span class="js-pnl" data-ticker="XLV">—</span> |
| [**SKWD**](../snapshots/SKWD-2026-12-30.md) Skyward Specialty Insurance | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-02 | $55.01 | $64.16 | 🟢 +16.6% | +2.9R | -19.2% | +10.6% | 88일 | <span class="js-shares" data-ticker="SKWD">—</span> | <span class="js-pnl" data-ticker="SKWD">—</span> |
| [**SJM**](../snapshots/SJM-2026-12-30.md) J M Smucker | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-08 | $119.45 | $130.29 | 🟢 +9.1% | +1.9R | -12.8% | +14.0% | 82일 | <span class="js-shares" data-ticker="SJM">—</span> | <span class="js-pnl" data-ticker="SJM">—</span> |
| [**BR**](../snapshots/BR-2026-12-30.md) Broadridge Financial Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-04 | $180.62 | $198.05 | 🟢 +9.7% | +1.8R | -13.6% | +15.1% | 25일 | <span class="js-shares" data-ticker="BR">—</span> | <span class="js-pnl" data-ticker="BR">—</span> |
| [**AAPL**](../snapshots/AAPL-2026-12-30.md) Apple | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 07-13 | $318.73 | $343.40 | 🟢 +7.7% | +1.6R | -11.8% | +15.7% | 관측 170일 | <span class="js-shares" data-ticker="AAPL">—</span> | <span class="js-pnl" data-ticker="AAPL">—</span> |
| [**HUM**](../snapshots/HUM-2026-12-30.md) Humana | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $404.07 | $445.52 | 🟢 +10.3% | +1.5R | -15.6% | +22.0% | 85일 | <span class="js-shares" data-ticker="HUM">—</span> | <span class="js-pnl" data-ticker="HUM">—</span> |
| [**ICE**](../snapshots/ICE-2026-12-30.md) Intercontinental Exchange | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-09 | $174.05 | $182.30 | 🟢 +4.7% | +1.0R | -8.9% | +17.4% | 50일 | <span class="js-shares" data-ticker="ICE">—</span> | <span class="js-pnl" data-ticker="ICE">—</span> |
| [**GEN**](../snapshots/GEN-2026-12-30.md) Gen Digital | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-11 | $31.32 | $33.33 | 🟢 +6.4% | +0.9R | -12.7% | +27.1% | 18일 | <span class="js-shares" data-ticker="GEN">—</span> | <span class="js-pnl" data-ticker="GEN">—</span> |
| [**OMC**](../snapshots/OMC-2026-12-30.md) Omnicom Group | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-04 | $87.51 | $91.10 | 🟢 +4.1% | +0.7R | -9.4% | +23.4% | 55일 | <span class="js-shares" data-ticker="OMC">—</span> | <span class="js-pnl" data-ticker="OMC">—</span> |
| [**REGN**](../snapshots/REGN-2026-12-30.md) Regeneron Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-15 | $1,010.46 | $1,048.05 | 🟢 +3.7% | +0.7R | -8.9% | +22.8% | 14일 | <span class="js-shares" data-ticker="REGN">—</span> | <span class="js-pnl" data-ticker="REGN">—</span> |
| [**RTX**](../snapshots/RTX-2026-12-30.md) RTX | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $203.16 | $208.96 | 🟢 +2.9% | +0.6R | -7.2% | +19.2% | 22일 | <span class="js-shares" data-ticker="RTX">—</span> | <span class="js-pnl" data-ticker="RTX">—</span> |
| [**XLE**](../snapshots/XLE-2026-12-30.md) 에너지 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-22 | $61.44 | $63.12 | 🟢 +2.7% | +0.6R | -6.9% | +18.7% | 7일 | <span class="js-shares" data-ticker="XLE">—</span> | <span class="js-pnl" data-ticker="XLE">—</span> |
| [**ZBRA**](../snapshots/ZBRA-2026-12-30.md) Zebra Technologies | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-17 | $323.18 | $332.21 | 🟢 +2.8% | +0.4R | -10.0% | +33.7% | 12일 | <span class="js-shares" data-ticker="ZBRA">—</span> | <span class="js-pnl" data-ticker="ZBRA">—</span> |
| [**NSC**](../snapshots/NSC-2026-12-30.md) Norfolk Southern | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-23 | $329.99 | $334.81 | 🟢 +1.5% | +0.4R | -5.5% | +19.1% | 6일 | <span class="js-shares" data-ticker="NSC">—</span> | <span class="js-pnl" data-ticker="NSC">—</span> |
| [**ED**](../snapshots/ED-2026-12-30.md) Consolidated Edison | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-23 | $116.58 | $117.88 | 🟢 +1.1% | +0.3R | -4.5% | +15.8% | 6일 | <span class="js-shares" data-ticker="ED">—</span> | <span class="js-pnl" data-ticker="ED">—</span> |
| [**AON**](../snapshots/AON-2026-12-30.md) Aon | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-24 | $328.80 | $331.11 | 🟢 +0.7% | +0.2R | -4.9% | +20.4% | 5일 | <span class="js-shares" data-ticker="AON">—</span> | <span class="js-pnl" data-ticker="AON">—</span> |
| [**DE**](../snapshots/DE-2026-12-30.md) Deere | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-22 | $630.64 | $636.34 | 🟢 +0.9% | +0.2R | -6.8% | +28.5% | 7일 | <span class="js-shares" data-ticker="DE">—</span> | <span class="js-pnl" data-ticker="DE">—</span> |
| [**DLTR**](../snapshots/DLTR-2026-12-30.md) Dollar Tree | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $150.17 | $151.14 | 🟢 +0.6% | +0.1R | -8.1% | +36.8% | 22일 | <span class="js-shares" data-ticker="DLTR">—</span> | <span class="js-pnl" data-ticker="DLTR">—</span> |
| [**XLP**](../snapshots/XLP-2026-12-30.md) 필수소비재 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-28 | $89.27 | $89.24 | 🔴 -0.0% | -0.0R | -2.8% | +14.4% | 1일 | <span class="js-shares" data-ticker="XLP">—</span> | <span class="js-pnl" data-ticker="XLP">—</span> |
| [**PYPL**](../snapshots/PYPL-2026-12-30.md) PayPal | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-29 | $56.95 | $56.49 | 🔴 -0.8% | -0.2R | -4.3% | +26.3% | 61일 | <span class="js-shares" data-ticker="PYPL">—</span> | <span class="js-pnl" data-ticker="PYPL">—</span> |
| [**ALLE**](../snapshots/ALLE-2026-12-30.md) Allegion | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-17 | $186.75 | $183.67 | 🔴 -1.6% | -0.4R | -3.1% | +25.6% | 42일 | <span class="js-shares" data-ticker="ALLE">—</span> | <span class="js-pnl" data-ticker="ALLE">—</span> |
| [**PSX**](../snapshots/PSX-2026-12-30.md) Phillips 66 | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $269.72 | $261.96 | 🔴 -2.9% | -0.5R | -3.5% | +35.0% | 85일 | <span class="js-shares" data-ticker="PSX">—</span> | <span class="js-pnl" data-ticker="PSX">—</span> |
| [**VRTX**](../snapshots/VRTX-2026-12-30.md) Vertex Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-23 | $538.54 | $522.24 | 🔴 -3.0% | -0.5R | -2.9% | +33.1% | 36일 | <span class="js-shares" data-ticker="VRTX">—</span> | <span class="js-pnl" data-ticker="VRTX">—</span> |
| [**PSA**](../snapshots/PSA-2026-12-30.md) Public Storage | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-02 | $333.24 | $325.45 | 🔴 -2.3% | -0.6R | -1.8% | +23.2% | 57일 | <span class="js-shares" data-ticker="PSA">—</span> | <span class="js-pnl" data-ticker="PSA">—</span> |
| [**SWKS**](../snapshots/SWKS-2026-12-30.md) Skyworks Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $83.91 | $78.53 | 🔴 -6.4% | -0.6R | -4.1% | +61.6% | 85일 | <span class="js-shares" data-ticker="SWKS">—</span> | <span class="js-pnl" data-ticker="SWKS">—</span> |
| [**NDSN**](../snapshots/NDSN-2026-12-30.md) Nordson | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $334.43 | $325.11 | 🔴 -2.8% | -0.8R | -0.9% | +21.9% | 85일 | <span class="js-shares" data-ticker="NDSN">—</span> | <span class="js-pnl" data-ticker="NDSN">—</span> |
| [**DOCU**](../snapshots/DOCU-2026-12-30.md) DocuSign | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-23 | $85.27 | $80.95 | 🔴 -5.1% | -0.8R | -1.6% | +39.8% | 67일 | <span class="js-shares" data-ticker="DOCU">—</span> | <span class="js-pnl" data-ticker="DOCU">—</span> |
| [**LLY**](../snapshots/LLY-2026-12-30.md) Eli Lilly | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-16 | $1,431.67 | $1,350.68 | 🔴 -5.7% | -0.9R | -0.4% | +37.9% | 43일 | <span class="js-shares" data-ticker="LLY">—</span> | <span class="js-pnl" data-ticker="LLY">—</span> |
| [**BBY**](../snapshots/BBY-2026-12-30.md) Best Buy | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $104.10 | $95.11 | 🔴 -8.6% | -1.2R | +1.6% | +48.9% | 49일 | <span class="js-shares" data-ticker="BBY">—</span> | <span class="js-pnl" data-ticker="BBY">—</span> |

**합계** 32포지션 · 평균 +0.8R · 양의 R 21/32

<script type="application/json" id="pos-data">
[{"ticker": "LH", "entry": 308.6499938964844, "stop": 294.24045744138505, "current": 383.9700012207031, "r": 5.2270944009142}, {"ticker": "ADP", "entry": 260.260009765625, "stop": 248.3662021038046, "current": 321.3599853515625, "r": 5.137124907616495}, {"ticker": "KO", "entry": 82.6500015258789, "stop": 79.58074854770946, "current": 94.70999908447266, "r": 3.929294080472487}, {"ticker": "XLV", "entry": 165.36000061035156, "stop": 160.2250376804351, "current": 181.7100067138672, "r": 3.184055333342317}, {"ticker": "SKWD", "entry": 55.0099983215332, "stop": 51.816288771641226, "current": 64.16000366210938, "r": 2.8650086044567384}, {"ticker": "SJM", "entry": 119.44999694824219, "stop": 113.63428139942769, "current": 130.2899932861328, "r": 1.8639144653662274}, {"ticker": "BR", "entry": 180.6199951171875, "stop": 171.1653762959205, "current": 198.0500030517578, "r": 1.843544225745376}, {"ticker": "AAPL", "entry": 318.7300109863281, "stop": 303.02416303776556, "current": 343.3999938964844, "r": 1.5707514163483356}, {"ticker": "HUM", "entry": 404.07000732421875, "stop": 376.2195775037673, "current": 445.5199890136719, "r": 1.48830671399603}, {"ticker": "ICE", "entry": 174.0500030517578, "stop": 166.04758127805644, "current": 182.3000030517578, "r": 1.0309379127094067}, {"ticker": "GEN", "entry": 31.31999969482422, "stop": 29.110954858905366, "current": 33.33000183105469, "r": 0.9098964871821661}, {"ticker": "OMC", "entry": 87.51000213623047, "stop": 82.52298586621299, "current": 91.0999984741211, "r": 0.7198685834401827}, {"ticker": "REGN", "entry": 1010.4600219726562, "stop": 955.0830802562684, "current": 1048.050048828125, "r": 0.6788028679515296}, {"ticker": "RTX", "entry": 203.16000366210938, "stop": 193.9815594859226, "current": 208.9550018310547, "r": 0.6313704215775775}, {"ticker": "XLE", "entry": 61.435001373291016, "stop": 58.73803212344134, "current": 63.119998931884766, "r": 0.6247744792372663}, {"ticker": "ZBRA", "entry": 323.17999267578125, "stop": 299.00830993316214, "current": 332.2099914550781, "r": 0.37357758148030507}, {"ticker": "NSC", "entry": 329.989990234375, "stop": 316.23726617391543, "current": 334.80999755859375, "r": 0.35047655308352643}, {"ticker": "ED", "entry": 116.58000183105469, "stop": 112.6053608372066, "current": 117.87999725341797, "r": 0.3270724134268739}, {"ticker": "AON", "entry": 328.79998779296875, "stop": 314.8067135416868, "current": 331.1099853515625, "r": 0.16507913138214436}, {"ticker": "DE", "entry": 630.6400146484375, "stop": 593.2892846483599, "current": 636.3400268554688, "r": 0.15260778589921536}, {"ticker": "DLTR", "entry": 150.1699981689453, "stop": 138.8612122009374, "current": 151.13999938964844, "r": 0.0857741249544573}, {"ticker": "XLP", "entry": 89.2699966430664, "stop": 86.69696537068366, "current": 89.23999786376953, "r": -0.011658925260202804}, {"ticker": "PYPL", "entry": 56.95000076293945, "stop": 54.0682841670979, "current": 56.4900016784668, "r": -0.15962676036097917}, {"ticker": "ALLE", "entry": 186.75, "stop": 177.97017673221018, "current": 183.6699981689453, "r": -0.3508045363913148}, {"ticker": "PSX", "entry": 269.7200012207031, "stop": 252.91199946436447, "current": 261.9599914550781, "r": -0.46168544471376766}, {"ticker": "VRTX", "entry": 538.5399780273438, "stop": 507.2052884557284, "current": 522.239990234375, "r": -0.5201898603691342}, {"ticker": "PSA", "entry": 333.239990234375, "stop": 319.71498797053954, "current": 325.45001220703125, "r": -0.5759687041364416}, {"ticker": "SWKS", "entry": 83.91000366210938, "stop": 75.31621799170047, "current": 78.52999877929688, "r": -0.626034333313378}, {"ticker": "NDSN", "entry": 334.42999267578125, "stop": 322.0358625562242, "current": 325.1099853515625, "r": -0.7519694592775354}, {"ticker": "DOCU", "entry": 85.2699966430664, "stop": 79.68353783727808, "current": 80.94999694824219, "r": -0.7732984069171183}, {"ticker": "LLY", "entry": 1431.6700439453125, "stop": 1345.3723470477985, "current": 1350.6800537109375, "r": -0.9384953845356687}, {"ticker": "BBY", "entry": 104.09500122070312, "stop": 96.58620672795256, "current": 95.1050033569336, "r": -1.1972624730173405}]
</script>

!!! warning "투자 유의 / Disclaimer"
    자동 규칙이 낸 신호를 기록한 개인 사이트입니다. **투자 자문이 아니며**, 매매 판단과 책임은 본인에게 있습니다.
    수치는 yfinance 기준이며 늦거나 틀릴 수 있습니다.

