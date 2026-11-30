# CH01 Evidence — 성장 프로필 단위·계산 일관성

| 항목 | 값 |
|---|---|
| 대상 | `configs/profiles/p0-launch.yaml`, `p1-growth.yaml`, `p2-network.yaml` |
| 검사 | `tests/profiles/check_profiles.py` |
| 실행일 | 2026-11-30 |
| 기준 commit | `be52c72` (branch `session-2026-11-30`. 실행 당시 작업 트리와 이 커밋의 트리가 같다) |
| 환경 | macOS 26.6.2 arm64, uv 0.11.3, Python 3.13.5, PyYAML 6.0.4 |
| 분류 | MEASURED_LOCAL (산술 검증). 프로필 수치 자체는 ASSUMPTION |

## 검사 항목

1. 모든 프로필의 `classification`이 `ASSUMPTION`이다
2. 필수 필드가 있고 타입이 맞으며 값이 양수다. `operating_hours` ∈ (0, 24], `mean_lines_per_order` ≥ 1
3. `daily_orders / (operating_hours × 3600)` 가 헌법 §2.2의 평균 유입과 ±2% 안에서 일치한다
4. 평균 유입 × `burst_multiplier` 가 헌법의 10배 순간 유입과 ±2% 안에서 일치한다
5. `daily_orders × events_per_order_target` 가 헌법의 "일 이벤트 대략"과 ±5% 안에서 일치한다
6. 센터·주문·SKU·고객사가 P0 < P1 < P2로 엄격히 증가한다
7. 헌법 대조값 `stated.{daily_events_approx, avg_order_rate_per_s, burst_order_rate_per_s}`가 모두 있다. 없으면 3~5번이 조용히 건너뛰어지므로 실패로 처리한다 (2026-11-30 Codex 검토 지적으로 추가)

허용 오차를 둔 이유: 헌법은 유입률을 유효숫자 2~3자리로 반올림했고, 이벤트 수는 "대략"으로 명시했다 (P1: 990,000 → 1,000,000).

## 실행 결과 (정상)

```text
$ uv run tests/profiles/check_profiles.py
| metric | P0 | P1 | P2 |
|---|---:|---:|---:|
| centers | 1 | 3 | 10 |
| orders/day | 1,000 | 30,000 | 300,000 |
| lines/day | 2,000 | 60,000 | 600,000 |
| orders/day/center | 1,000 | 10,000 | 30,000 |
| op h/day | 12 | 16 | 20 |
| orders/s avg | 0.023 | 0.521 | 4.167 |
| orders/s x10 | 0.23 | 5.21 | 41.67 |
| events/day | 30,000 | 990,000 | 9,900,000 |
| events/s avg | 0.7 | 17.2 | 137.5 |
| events/s x10 | 7 | 172 | 1,375 |

OK 3 profiles, all checks passed
exit=0
```

## 반례 (검사가 실제로 실패를 잡는지)

프로필 사본에서 P1 `operating_hours: 16 → 8`, P2 `clients: 1000 → 50`으로 바꾸고 실행했다.

```text
$ uv run tests/profiles/check_profiles.py <scratch copy>
FAIL P1: avg_order_rate_per_s derived 1.0417 vs stated 0.52 (tol 2%)
FAIL P1: burst_order_rate_per_s derived 10.4167 vs stated 5.2 (tol 2%)
FAIL clients must strictly increase P0<P1<P2: [10, 100, 50]
exit=1
```

### 반례 2 — 헌법 대조값 누락

P1 사본에서 `stated:` 블록을 지우고 실행했다.

```text
FAIL p1-growth.yaml: stated.daily_events_approx missing — constitution cross-check would be skipped
FAIL p1-growth.yaml: stated.avg_order_rate_per_s missing — constitution cross-check would be skipped
FAIL p1-growth.yaml: stated.burst_order_rate_per_s missing — constitution cross-check would be skipped
exit=1
```

## 검증하지 않은 것

- 프로필 수치의 **현실성**. 가정일 뿐이다. 이 검사는 내부 산술만 확인한다
- 단일 노드가 P2 피크를 감당하는지 (CH01-C05 `NOT_RUN`)
- 입고·재고 조정 이벤트를 포함한 실제 이벤트 수 (CH04 이후 시뮬레이터가 집계)
