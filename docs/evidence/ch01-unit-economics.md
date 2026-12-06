# CH01 Evidence — P0 단위 경제성 계산

| 항목 | 값 |
|---|---|
| 입력 | `configs/economics/p0-unit-economics.yaml` (ASSUMPTION), `configs/profiles/p0-launch.yaml` |
| 계산·검사 | `tests/economics/check_unit_economics.py` |
| 실행일 | 2026-11-30 (수정 이력 3 반영 재실행 2026-12-01) |
| 기준 commit | `be52c72` (branch `session-2026-11-30`. 실행 당시 작업 트리와 이 커밋의 트리가 같다) |
| 환경 | macOS 26.6.2 arm64, uv 0.11.3, Python 3.13.5, PyYAML 6.0.4 |
| 분류 | 입력 ASSUMPTION, 결과 ESTIMATE (산술) |

## 검사 항목
1. `classification: ASSUMPTION`이고, 연결된 profile id가 일치한다
2. 모든 수치가 0 이상이고, 반품률은 [0, 1) 범위다
3. 노동 단가가 2026 최저임금(10,320원) 이상이다
4. 배송비가 운송사 원가 이상이고, 부자재비가 부자재 원가 이상이다 (pass-through 항목에서 역마진이 없어야 한다)
5. 반품 회수운임 청구액이 회수 원가 이상이다. 물류 과실 비율·재출고 비율은 [0, 1], 노동 가동률은 (0, 1] 범위다 (2026-11-30~12-01 추가)
6. 민감도: 가정 7개를 하나씩 범위 끝으로 바꿔 월 손익과 손익분기를 다시 계산한다 (보고만 하고 판정하지 않는다)

손실 결과는 실패로 보지 않는다. 보고만 한다.

손익분기는 영업이익이 0 이상이 되는 최소 정수 일 물량이다(올림).

**수정 이력 3 (2026-12-01):** 물류 과실 반품의 재출고 비용(운송 + 부자재 + 피킹/포장 유급 노동)과 민감도 표를 추가했다. 손익분기 1,298 → 1,315건/일, 월 영업손익 −825.9만 → −861.7만원.

**수정 이력 2 (2026-11-30):** 저자 결정에 따라 반품 회수운임을 사유별로 나누고(물류 과실 10%는 Sangja 부담) 하이브리드 인력 모델을 가동률 75%로 근사했다. 그 결과 손익분기가 1,100에서 1,298건/일로, 월 영업손익이 −324.3만에서 −825.9만원으로 바뀌었다. 아래 결과는 수정 후 실행분이다.

**수정 이력 1 (2026-11-30):** 첫 실행은 손익분기를 반올림해 1,099로 출력했다. Codex 검토 지적으로 올림으로 고쳤다. 53.0% 라벨도 "배송 pass-through 제외"에서 "배송 매출과 차익 모두 제외"로 고쳤다.

## 실행 결과 (정상)

```text
$ uv run tests/economics/check_unit_economics.py
| revenue per order (KRW) | |
|---|---:|
| outbound | 1,200 |
| packaging | 450 |
| shipping | 2,600 |
| inbound (steady state: units in = units out) | 144 |
| storage (monthly fee / monthly orders) | 137 |
| returns (non-fault: processing + freight re-billed) | 230 |
| **total** | 4,761 |

| variable cost per order (KRW) | |
|---|---:|
| carrier | 2,200 |
| packaging material | 300 |
| labor (160.2 s net / 75% = 213.6 s paid) | 890 |
| return freight (all returns) | 110 |
| re-shipment of fault returns | 16 |
| **total** | 3,516 |

| P0 monthly | |
|---|---:|
| orders/month | 22,000 |
| contribution margin/order (KRW) | 1,245 |
| contribution margin rate | 26.1% |
| CM rate excl. outbound shipping (revenue and spread) | 39.1% |
| contribution margin/month (KRW) | 27,383,500 |
| fixed cost/month (KRW) | 36,000,000 |
| operating profit/month (KRW) | -8,616,500 |
| breakeven orders/day | 1,315 |
| inventory on hand (CBM) | 100.8 |
| direct labor hours/day (net) | 44.5 |
| direct labor hours/day (paid) | 59.3 |

| sensitivity (one at a time) | base | low → profit/month, breakeven | high → profit/month, breakeven |
|---|---:|---:|---:|
| labor_utilization | 0.75 | 0.6 → -1,353만, 1,603 | 0.85 → -630만, 1,213 |
| carrier_cost_per_parcel | 2,200 | 2,000 → -419만, 1,132 | 2,400 → -1,304만, 1,568 |
| pick_seconds_per_line | 45 | 30 → -493만, 1,159 | 60 → -1,230만, 1,520 |
| return_rate | 0.05 | 0.03 → -923만, 1,345 | 0.1 → -708만, 1,245 |
| return_fault_share | 0.1 | 0.04 → -807만, 1,289 | 0.2 → -954만, 1,361 |
| days_of_cover | 21 | 14 → -962만, 1,365 | 30 → -732만, 1,256 |
| outbound_per_order | 1,000 | 900 → -1,082만, 1,430 | 1,200 → -422만, 1,133 |

OK unit economics sanity checks passed
exit=0
```

## 반례

설정 사본에서 `labor_per_hour: 15000 → 9000`, `carrier_cost_per_parcel: 2200 → 2800`, `labor_utilization: 0.75 → 1.2`, `return_shipping_per_parcel: 2600 → 1800`, `reship_share_of_fault_returns: 1.0 → 1.5`로 바꿨다.

```text
FAIL reship_share_of_fault_returns must be in [0, 1]
FAIL labor_utilization must be in (0, 1]
FAIL labor_per_hour below 2026 minimum wage 10320
FAIL shipping fee below carrier cost
FAIL return shipping fee below carrier cost
exit=1
```

## 검증하지 않은 것
- 단가의 현실성. 국내 3PL 공개 단가표를 찾지 못했다
- 민감도는 가정 7개를 하나씩만 바꿨다. 여러 가정의 동시 변화와 라인 수·고정비 변화는 보지 않았다. 범위는 판단으로 정했으므로 순위가 범위에 의존한다
- 가동률 75%와 물류 과실 10%의 현실성 (CH04 시뮬레이터, CH11 반품에서 다시 본다)
