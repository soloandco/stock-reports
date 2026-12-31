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
| [**LH**](../snapshots/LH-2027-01-01.md) Labcorp | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $308.65 | $381.21 | 🟢 +23.5% | +5.0R | -22.8% | -0.1% | 87일 | <span class="js-shares" data-ticker="LH">—</span> | <span class="js-pnl" data-ticker="LH">—</span> |
| [**ADP**](../snapshots/ADP-2027-01-01.md) Automatic Data Processing | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $260.26 | $317.76 | 🟢 +22.1% | +4.8R | -21.8% | +0.6% | 87일 | <span class="js-shares" data-ticker="ADP">—</span> | <span class="js-pnl" data-ticker="ADP">—</span> |
| [**KO**](../snapshots/KO-2027-01-01.md) Coca-Cola | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 06-30 | $82.65 | $93.26 | 🟢 +12.8% | +3.5R | -14.7% | +5.1% | 관측 185일 | <span class="js-shares" data-ticker="KO">—</span> | <span class="js-pnl" data-ticker="KO">—</span> |
| [**XLV**](../snapshots/XLV-2027-01-01.md) 헬스케어 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 09-11 | $165.36 | $179.66 | 🟢 +8.6% | +2.8R | -10.8% | +6.3% | 111일 | <span class="js-shares" data-ticker="XLV">—</span> | <span class="js-pnl" data-ticker="XLV">—</span> |
| [**SKWD**](../snapshots/SKWD-2027-01-01.md) Skyward Specialty Insurance | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-02 | $55.01 | $63.67 | 🟢 +15.7% | +2.7R | -18.6% | +11.5% | 90일 | <span class="js-shares" data-ticker="SKWD">—</span> | <span class="js-pnl" data-ticker="SKWD">—</span> |
| [**BR**](../snapshots/BR-2027-01-01.md) Broadridge Financial Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-04 | $180.62 | $196.19 | 🟢 +8.6% | +1.6R | -12.8% | +16.2% | 27일 | <span class="js-shares" data-ticker="BR">—</span> | <span class="js-pnl" data-ticker="BR">—</span> |
| [**SJM**](../snapshots/SJM-2027-01-01.md) J M Smucker | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-08 | $119.45 | $128.47 | 🟢 +7.6% | +1.6R | -11.5% | +15.6% | 84일 | <span class="js-shares" data-ticker="SJM">—</span> | <span class="js-pnl" data-ticker="SJM">—</span> |
| [**HUM**](../snapshots/HUM-2027-01-01.md) Humana | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $404.07 | $439.47 | 🟢 +8.8% | +1.3R | -14.4% | +23.6% | 87일 | <span class="js-shares" data-ticker="HUM">—</span> | <span class="js-pnl" data-ticker="HUM">—</span> |
| [**AAPL**](../snapshots/AAPL-2027-01-01.md) Apple | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 07-13 | $318.73 | $337.33 | 🟢 +5.8% | +1.2R | -10.2% | +17.8% | 관측 172일 | <span class="js-shares" data-ticker="AAPL">—</span> | <span class="js-pnl" data-ticker="AAPL">—</span> |
| [**ICE**](../snapshots/ICE-2027-01-01.md) Intercontinental Exchange | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-09 | $174.05 | $179.72 | 🟢 +3.3% | +0.7R | -7.6% | +19.1% | 52일 | <span class="js-shares" data-ticker="ICE">—</span> | <span class="js-pnl" data-ticker="ICE">—</span> |
| [**XLE**](../snapshots/XLE-2027-01-01.md) 에너지 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-22 | $61.44 | $62.77 | 🟢 +2.2% | +0.5R | -6.4% | +19.4% | 9일 | <span class="js-shares" data-ticker="XLE">—</span> | <span class="js-pnl" data-ticker="XLE">—</span> |
| [**RTX**](../snapshots/RTX-2027-01-01.md) RTX | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $203.16 | $207.66 | 🟢 +2.2% | +0.5R | -6.6% | +19.9% | 24일 | <span class="js-shares" data-ticker="RTX">—</span> | <span class="js-pnl" data-ticker="RTX">—</span> |
| [**OMC**](../snapshots/OMC-2027-01-01.md) Omnicom Group | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-04 | $87.51 | $89.82 | 🟢 +2.6% | +0.5R | -8.1% | +25.2% | 57일 | <span class="js-shares" data-ticker="OMC">—</span> | <span class="js-pnl" data-ticker="OMC">—</span> |
| [**REGN**](../snapshots/REGN-2027-01-01.md) Regeneron Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-15 | $1,010.46 | $1,026.73 | 🟢 +1.6% | +0.3R | -7.0% | +25.4% | 16일 | <span class="js-shares" data-ticker="REGN">—</span> | <span class="js-pnl" data-ticker="REGN">—</span> |
| [**ZBRA**](../snapshots/ZBRA-2027-01-01.md) Zebra Technologies | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-17 | $323.18 | $323.30 | 🟢 +0.0% | +0.0R | -7.5% | +37.3% | 14일 | <span class="js-shares" data-ticker="ZBRA">—</span> | <span class="js-pnl" data-ticker="ZBRA">—</span> |
| [**GEN**](../snapshots/GEN-2027-01-01.md) Gen Digital | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-31 | $34.59 | $34.59 | ⚪ +0.0% | +0.0R | -6.1% | +30.3% | 0일 | <span class="js-shares" data-ticker="GEN">—</span> | <span class="js-pnl" data-ticker="GEN">—</span> |
| [**NSC**](../snapshots/NSC-2027-01-01.md) Norfolk Southern | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-23 | $329.99 | $329.43 | 🔴 -0.2% | -0.0R | -4.0% | +21.0% | 8일 | <span class="js-shares" data-ticker="NSC">—</span> | <span class="js-pnl" data-ticker="NSC">—</span> |
| [**DLTR**](../snapshots/DLTR-2027-01-01.md) Dollar Tree | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $150.17 | $147.44 | 🔴 -1.8% | -0.2R | -5.8% | +40.2% | 24일 | <span class="js-shares" data-ticker="DLTR">—</span> | <span class="js-pnl" data-ticker="DLTR">—</span> |
| [**DOCU**](../snapshots/DOCU-2027-01-01.md) DocuSign | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-23 | $85.27 | $82.63 | 🔴 -3.1% | -0.5R | -3.6% | +37.0% | 69일 | <span class="js-shares" data-ticker="DOCU">—</span> | <span class="js-pnl" data-ticker="DOCU">—</span> |
| [**PSX**](../snapshots/PSX-2027-01-01.md) Phillips 66 | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $269.72 | $260.28 | 🔴 -3.5% | -0.6R | -2.8% | +35.9% | 87일 | <span class="js-shares" data-ticker="PSX">—</span> | <span class="js-pnl" data-ticker="PSX">—</span> |
| [**ALLE**](../snapshots/ALLE-2027-01-01.md) Allegion | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-17 | $186.75 | $180.18 | 🔴 -3.5% | -0.7R | -1.2% | +28.0% | 44일 | <span class="js-shares" data-ticker="ALLE">—</span> | <span class="js-pnl" data-ticker="ALLE">—</span> |
| [**PYPL**](../snapshots/PYPL-2027-01-01.md) PayPal | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-29 | $56.95 | $54.48 | 🔴 -4.3% | -0.9R | -0.8% | +31.0% | 63일 | <span class="js-shares" data-ticker="PYPL">—</span> | <span class="js-pnl" data-ticker="PYPL">—</span> |
| [**SWKS**](../snapshots/SWKS-2027-01-01.md) Skyworks Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $83.91 | $76.51 | 🔴 -8.8% | -0.9R | -1.6% | +65.8% | 87일 | <span class="js-shares" data-ticker="SWKS">—</span> | <span class="js-pnl" data-ticker="SWKS">—</span> |
| [**LLY**](../snapshots/LLY-2027-01-01.md) Eli Lilly | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-16 | $1,431.67 | $1,326.08 | 🔴 -7.4% | -1.2R | +1.5% | +40.5% | 45일 | <span class="js-shares" data-ticker="LLY">—</span> | <span class="js-pnl" data-ticker="LLY">—</span> |
| [**PSA**](../snapshots/PSA-2027-01-01.md) Public Storage | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-02 | $333.24 | $316.56 | 🔴 -5.0% | -1.2R | +1.0% | +26.6% | 59일 | <span class="js-shares" data-ticker="PSA">—</span> | <span class="js-pnl" data-ticker="PSA">—</span> |
| [**NDSN**](../snapshots/NDSN-2027-01-01.md) Nordson | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $334.43 | $317.18 | 🔴 -5.2% | -1.4R | +1.5% | +25.0% | 87일 | <span class="js-shares" data-ticker="NDSN">—</span> | <span class="js-pnl" data-ticker="NDSN">—</span> |
| [**BBY**](../snapshots/BBY-2027-01-01.md) Best Buy | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $104.10 | $93.44 | 🔴 -10.2% | -1.4R | +3.4% | +51.6% | 51일 | <span class="js-shares" data-ticker="BBY">—</span> | <span class="js-pnl" data-ticker="BBY">—</span> |

**합계** 27포지션 · 평균 +0.7R · 양의 R 15/27

<script type="application/json" id="pos-data">
[{"ticker": "LH", "entry": 308.6499938964844, "stop": 294.24045744138505, "current": 381.2099914550781, "r": 5.035553904505777}, {"ticker": "ADP", "entry": 260.260009765625, "stop": 248.3662021038046, "current": 317.760009765625, "r": 4.834448448714812}, {"ticker": "KO", "entry": 82.6500015258789, "stop": 79.58074854770946, "current": 93.26000213623047, "r": 3.45686741556232}, {"ticker": "XLV", "entry": 165.36000061035156, "stop": 160.2250376804351, "current": 179.66000366210938, "r": 2.7848308248625337}, {"ticker": "SKWD", "entry": 55.0099983215332, "stop": 51.816288771641226, "current": 63.665000915527344, "r": 2.710015566157819}, {"ticker": "BR", "entry": 180.6199951171875, "stop": 171.1653762959205, "current": 196.19000244140625, "r": 1.646814918566146}, {"ticker": "SJM", "entry": 119.44999694824219, "stop": 113.63428139942769, "current": 128.47000122070312, "r": 1.5509706753624874}, {"ticker": "HUM", "entry": 404.07000732421875, "stop": 376.2195775037673, "current": 439.4700012207031, "r": 1.2710753164207562}, {"ticker": "AAPL", "entry": 318.7300109863281, "stop": 303.02416303776556, "current": 337.3299865722656, "r": 1.184270702661413}, {"ticker": "ICE", "entry": 174.0500030517578, "stop": 166.04758127805644, "current": 179.72000122070312, "r": 0.7085352821040773}, {"ticker": "XLE", "entry": 61.435001373291016, "stop": 58.73803212344134, "current": 62.77000045776367, "r": 0.4949997425988703}, {"ticker": "RTX", "entry": 203.16000366210938, "stop": 193.9815594859226, "current": 207.66000366210938, "r": 0.4902791708070876}, {"ticker": "OMC", "entry": 87.51000213623047, "stop": 82.52298586621299, "current": 89.81999969482422, "r": 0.4632023305160892}, {"ticker": "REGN", "entry": 1010.4600219726562, "stop": 955.0830802562684, "current": 1026.72998046875, "r": 0.29380384672414916}, {"ticker": "ZBRA", "entry": 323.17999267578125, "stop": 299.00830993316214, "current": 323.29998779296875, "r": 0.004964284798258029}, {"ticker": "GEN", "entry": 34.59000015258789, "stop": 32.49468729890742, "current": 34.59000015258789, "r": 0.0}, {"ticker": "NSC", "entry": 329.989990234375, "stop": 316.23726617391543, "current": 329.43499755859375, "r": -0.04035510880181973}, {"ticker": "DLTR", "entry": 150.1699981689453, "stop": 138.8612122009374, "current": 147.44000244140625, "r": -0.24140484533548556}, {"ticker": "DOCU", "entry": 85.2699966430664, "stop": 79.68353783727808, "current": 82.62999725341797, "r": -0.47257117279967087}, {"ticker": "PSX", "entry": 269.7200012207031, "stop": 252.91199946436447, "current": 260.2799987792969, "r": -0.5616374021287941}, {"ticker": "ALLE", "entry": 186.75, "stop": 177.97017673221018, "current": 180.18499755859375, "r": -0.7477374249081989}, {"ticker": "PYPL", "entry": 56.95000076293945, "stop": 54.0682841670979, "current": 54.47999954223633, "r": -0.8571284297239528}, {"ticker": "SWKS", "entry": 83.91000366210938, "stop": 75.31621799170047, "current": 76.51000213623047, "r": -0.8610875124986451}, {"ticker": "LLY", "entry": 1431.6700439453125, "stop": 1345.3723470477985, "current": 1326.0799560546875, "r": -1.2235562672781681}, {"ticker": "PSA", "entry": 333.239990234375, "stop": 319.71498797053954, "current": 316.55999755859375, "r": -1.233270971080125}, {"ticker": "NDSN", "entry": 334.42999267578125, "stop": 322.0358625562242, "current": 317.17999267578125, "r": -1.3917878732595117}, {"ticker": "BBY", "entry": 104.09500122070312, "stop": 96.58620672795256, "current": 93.44000244140625, "r": -1.4190025828491961}]
</script>

!!! warning "투자 유의 / Disclaimer"
    자동 규칙이 낸 신호를 기록한 개인 사이트입니다. **투자 자문이 아니며**, 매매 판단과 책임은 본인에게 있습니다.
    수치는 yfinance 기준이며 늦거나 틀릴 수 있습니다.

