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
| [**LH**](../snapshots/LH-2026-12-22.md) Labcorp | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $308.65 | $380.49 | 🟢 +23.3% | +5.0R | -22.7% | +0.1% | 77일 | <span class="js-shares" data-ticker="LH">—</span> | <span class="js-pnl" data-ticker="LH">—</span> |
| [**ADP**](../snapshots/ADP-2026-12-22.md) Automatic Data Processing | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $260.26 | $307.76 | 🟢 +18.3% | +4.0R | -19.3% | +3.9% | 77일 | <span class="js-shares" data-ticker="ADP">—</span> | <span class="js-pnl" data-ticker="ADP">—</span> |
| [**KO**](../snapshots/KO-2026-12-22.md) Coca-Cola | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 06-30 | $82.65 | $92.76 | 🟢 +12.2% | +3.3R | -14.2% | +5.6% | 관측 175일 | <span class="js-shares" data-ticker="KO">—</span> | <span class="js-pnl" data-ticker="KO">—</span> |
| [**PLTR**](../snapshots/PLTR-2026-12-22.md) Palantir | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-24 | $161.18 | $207.04 | 🟢 +28.5% | +2.5R | -30.9% | +21.8% | 27일 | <span class="js-shares" data-ticker="PLTR">—</span> | <span class="js-pnl" data-ticker="PLTR">—</span> |
| [**XLV**](../snapshots/XLV-2026-12-22.md) 헬스케어 섹터 ETF | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 09-11 | $165.36 | $178.08 | 🟢 +7.7% | +2.5R | -10.0% | +7.3% | 101일 | <span class="js-shares" data-ticker="XLV">—</span> | <span class="js-pnl" data-ticker="XLV">—</span> |
| [**SKWD**](../snapshots/SKWD-2026-12-22.md) Skyward Specialty Insurance | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-02 | $55.01 | $62.44 | 🟢 +13.5% | +2.3R | -17.0% | +13.7% | 80일 | <span class="js-shares" data-ticker="SKWD">—</span> | <span class="js-pnl" data-ticker="SKWD">—</span> |
| [**AAPL**](../snapshots/AAPL-2026-12-22.md) Apple | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 07-13 | $318.73 | $342.01 | 🟢 +7.3% | +1.5R | -11.4% | +16.2% | 관측 162일 | <span class="js-shares" data-ticker="AAPL">—</span> | <span class="js-pnl" data-ticker="AAPL">—</span> |
| [**HUM**](../snapshots/HUM-2026-12-22.md) Humana | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $404.07 | $439.80 | 🟢 +8.8% | +1.3R | -14.5% | +23.5% | 77일 | <span class="js-shares" data-ticker="HUM">—</span> | <span class="js-pnl" data-ticker="HUM">—</span> |
| [**BR**](../snapshots/BR-2026-12-22.md) Broadridge Financial Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-04 | $180.62 | $192.31 | 🟢 +6.5% | +1.2R | -11.0% | +18.5% | 17일 | <span class="js-shares" data-ticker="BR">—</span> | <span class="js-pnl" data-ticker="BR">—</span> |
| [**SJM**](../snapshots/SJM-2026-12-22.md) J M Smucker | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-08 | $119.45 | $124.48 | 🟢 +4.2% | +0.9R | -8.7% | +19.3% | 74일 | <span class="js-shares" data-ticker="SJM">—</span> | <span class="js-pnl" data-ticker="SJM">—</span> |
| [**ICE**](../snapshots/ICE-2026-12-22.md) Intercontinental Exchange | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-09 | $174.05 | $177.47 | 🟢 +2.0% | +0.4R | -6.4% | +20.6% | 42일 | <span class="js-shares" data-ticker="ICE">—</span> | <span class="js-pnl" data-ticker="ICE">—</span> |
| [**GEN**](../snapshots/GEN-2026-12-22.md) Gen Digital | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-11 | $31.32 | $32.26 | 🟢 +3.0% | +0.4R | -9.8% | +31.3% | 10일 | <span class="js-shares" data-ticker="GEN">—</span> | <span class="js-pnl" data-ticker="GEN">—</span> |
| [**REGN**](../snapshots/REGN-2026-12-22.md) Regeneron Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-15 | $1,010.46 | $1,029.86 | 🟢 +1.9% | +0.4R | -7.3% | +25.0% | 6일 | <span class="js-shares" data-ticker="REGN">—</span> | <span class="js-pnl" data-ticker="REGN">—</span> |
| [**RTX**](../snapshots/RTX-2026-12-22.md) RTX | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $203.16 | $205.42 | 🟢 +1.1% | +0.2R | -5.6% | +21.2% | 14일 | <span class="js-shares" data-ticker="RTX">—</span> | <span class="js-pnl" data-ticker="RTX">—</span> |
| [**ZBRA**](../snapshots/ZBRA-2026-12-22.md) Zebra Technologies | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-17 | $323.18 | $327.53 | 🟢 +1.3% | +0.2R | -8.7% | +35.6% | 4일 | <span class="js-shares" data-ticker="ZBRA">—</span> | <span class="js-pnl" data-ticker="ZBRA">—</span> |
| [**HSIC**](../snapshots/HSIC-2026-12-22.md) Henry Schein | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-21 | $86.10 | $86.10 | ⚪ +0.0% | +0.0R | -5.2% | +25.9% | 0일 | <span class="js-shares" data-ticker="HSIC">—</span> | <span class="js-pnl" data-ticker="HSIC">—</span> |
| [**OMC**](../snapshots/OMC-2026-12-22.md) Omnicom Group | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-04 | $87.51 | $87.49 | 🔴 -0.0% | -0.0R | -5.7% | +28.5% | 47일 | <span class="js-shares" data-ticker="OMC">—</span> | <span class="js-pnl" data-ticker="OMC">—</span> |
| [**DLTR**](../snapshots/DLTR-2026-12-22.md) Dollar Tree | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 12-07 | $150.17 | $145.50 | 🔴 -3.1% | -0.4R | -4.6% | +42.1% | 14일 | <span class="js-shares" data-ticker="DLTR">—</span> | <span class="js-pnl" data-ticker="DLTR">—</span> |
| [**VRTX**](../snapshots/VRTX-2026-12-22.md) Vertex Pharmaceuticals | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-23 | $538.54 | $524.14 | 🔴 -2.7% | -0.5R | -3.2% | +32.6% | 28일 | <span class="js-shares" data-ticker="VRTX">—</span> | <span class="js-pnl" data-ticker="VRTX">—</span> |
| [**NDSN**](../snapshots/NDSN-2026-12-22.md) Nordson | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $334.43 | $328.12 | 🔴 -1.9% | -0.5R | -1.9% | +20.8% | 77일 | <span class="js-shares" data-ticker="NDSN">—</span> | <span class="js-pnl" data-ticker="NDSN">—</span> |
| [**PYPL**](../snapshots/PYPL-2026-12-22.md) PayPal | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-29 | $56.95 | $55.42 | 🔴 -2.7% | -0.5R | -2.4% | +28.8% | 53일 | <span class="js-shares" data-ticker="PYPL">—</span> | <span class="js-pnl" data-ticker="PYPL">—</span> |
| [**SWKS**](../snapshots/SWKS-2026-12-22.md) Skyworks Solutions | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $83.91 | $79.30 | 🔴 -5.5% | -0.5R | -5.0% | +60.0% | 77일 | <span class="js-shares" data-ticker="SWKS">—</span> | <span class="js-pnl" data-ticker="SWKS">—</span> |
| [**ALLE**](../snapshots/ALLE-2026-12-22.md) Allegion | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-17 | $186.75 | $180.56 | 🔴 -3.3% | -0.7R | -1.4% | +27.7% | 34일 | <span class="js-shares" data-ticker="ALLE">—</span> | <span class="js-pnl" data-ticker="ALLE">—</span> |
| [**PSA**](../snapshots/PSA-2026-12-22.md) Public Storage | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-02 | $333.24 | $320.55 | 🔴 -3.8% | -0.9R | -0.3% | +25.1% | 49일 | <span class="js-shares" data-ticker="PSA">—</span> | <span class="js-pnl" data-ticker="PSA">—</span> |
| [**DOCU**](../snapshots/DOCU-2026-12-22.md) DocuSign | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-23 | $85.27 | $79.60 | 🔴 -6.6% | -1.0R | +0.1% | +42.2% | 59일 | <span class="js-shares" data-ticker="DOCU">—</span> | <span class="js-pnl" data-ticker="DOCU">—</span> |
| [**PSX**](../snapshots/PSX-2026-12-22.md) Phillips 66 | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 10-05 | $269.72 | $248.65 | 🔴 -7.8% | -1.3R | +1.7% | +42.3% | 77일 | <span class="js-shares" data-ticker="PSX">—</span> | <span class="js-pnl" data-ticker="PSX">—</span> |
| [**LLY**](../snapshots/LLY-2026-12-22.md) Eli Lilly | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-16 | $1,431.67 | $1,313.71 | 🔴 -8.2% | -1.4R | +2.4% | +41.8% | 35일 | <span class="js-shares" data-ticker="LLY">—</span> | <span class="js-pnl" data-ticker="LLY">—</span> |
| [**BBY**](../snapshots/BBY-2026-12-22.md) Best Buy | <span class="verdict-sort">0</span><span class="verdict verdict-buy">매수</span> | 11-10 | $104.10 | $91.88 | 🔴 -11.7% | -1.6R | +5.1% | +54.2% | 41일 | <span class="js-shares" data-ticker="BBY">—</span> | <span class="js-pnl" data-ticker="BBY">—</span> |

**합계** 28포지션 · 평균 +0.6R · 양의 R 15/28

<script type="application/json" id="pos-data">
[{"ticker": "LH", "entry": 308.6499938964844, "stop": 294.24045744138505, "current": 380.489990234375, "r": 4.985586910567653}, {"ticker": "ADP", "entry": 260.260009765625, "stop": 248.3662021038046, "current": 307.760009765625, "r": 3.9936748054600626}, {"ticker": "KO", "entry": 82.6500015258789, "stop": 79.58074854770946, "current": 92.76000213623047, "r": 3.2939613261795517}, {"ticker": "PLTR", "entry": 161.17999267578125, "stop": 142.97678821615244, "current": 207.0399932861328, "r": 2.519336675696864}, {"ticker": "XLV", "entry": 165.36000061035156, "stop": 160.2250376804351, "current": 178.0800018310547, "r": 2.4771359393065846}, {"ticker": "SKWD", "entry": 55.0099983215332, "stop": 51.816288771641226, "current": 62.439998626708984, "r": 2.3264483476360867}, {"ticker": "AAPL", "entry": 318.7300109863281, "stop": 303.02416303776556, "current": 342.010009765625, "r": 1.4822503602186927}, {"ticker": "HUM", "entry": 404.07000732421875, "stop": 376.2195775037673, "current": 439.7950134277344, "r": 1.2827452335145522}, {"ticker": "BR", "entry": 180.6199951171875, "stop": 171.1653762959205, "current": 192.30999755859375, "r": 1.2364329712701947}, {"ticker": "SJM", "entry": 119.44999694824219, "stop": 113.63428139942769, "current": 124.4800033569336, "r": 0.8648989735608283}, {"ticker": "ICE", "entry": 174.0500030517578, "stop": 166.04758127805644, "current": 177.47000122070312, "r": 0.42737039681969374}, {"ticker": "GEN", "entry": 31.31999969482422, "stop": 29.110954858905366, "current": 32.2599983215332, "r": 0.4255226564100007}, {"ticker": "REGN", "entry": 1010.4600219726562, "stop": 955.0830802562684, "current": 1029.8599853515625, "r": 0.35032565500389806}, {"ticker": "RTX", "entry": 203.16000366210938, "stop": 193.9815594859226, "current": 205.4199981689453, "r": 0.24622849618668807}, {"ticker": "ZBRA", "entry": 323.17999267578125, "stop": 299.00830993316214, "current": 327.5299987792969, "r": 0.17996289914254773}, {"ticker": "HSIC", "entry": 86.0999984741211, "stop": 81.63234226536974, "current": 86.0999984741211, "r": 0.0}, {"ticker": "OMC", "entry": 87.51000213623047, "stop": 82.52298586621299, "current": 87.48999786376953, "r": -0.0040112707434314014}, {"ticker": "DLTR", "entry": 150.1699981689453, "stop": 138.8612122009374, "current": 145.5, "r": -0.41295309524440016}, {"ticker": "VRTX", "entry": 538.5399780273438, "stop": 507.2052884557284, "current": 524.1400146484375, "r": -0.45955340792495086}, {"ticker": "NDSN", "entry": 334.42999267578125, "stop": 322.0358625562242, "current": 328.1199951171875, "r": -0.5091117728897337}, {"ticker": "PYPL", "entry": 56.95000076293945, "stop": 54.0682841670979, "current": 55.41999816894531, "r": -0.5309344424090847}, {"ticker": "SWKS", "entry": 83.91000366210938, "stop": 75.31621799170047, "current": 79.30000305175781, "r": -0.5364342080609757}, {"ticker": "ALLE", "entry": 186.75, "stop": 177.97017673221018, "current": 180.55999755859375, "r": -0.705025859018741}, {"ticker": "PSA", "entry": 333.239990234375, "stop": 319.71498797053954, "current": 320.54998779296875, "r": -0.9382625003574366}, {"ticker": "DOCU", "entry": 85.2699966430664, "stop": 79.68353783727808, "current": 79.5999984741211, "r": -1.0149539030110504}, {"ticker": "PSX", "entry": 269.7200012207031, "stop": 252.91199946436447, "current": 248.64999389648438, "r": -1.2535700334677085}, {"ticker": "LLY", "entry": 1431.6700439453125, "stop": 1345.3723470477985, "current": 1313.7099609375, "r": -1.3668972318913715}, {"ticker": "BBY", "entry": 104.09500122070312, "stop": 96.58620672795256, "current": 91.87999725341797, "r": -1.6267596588344828}]
</script>

!!! warning "투자 유의 / Disclaimer"
    자동 규칙이 낸 신호를 기록한 개인 사이트입니다. **투자 자문이 아니며**, 매매 판단과 책임은 본인에게 있습니다.
    수치는 yfinance 기준이며 늦거나 틀릴 수 있습니다.

