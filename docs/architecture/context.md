# System Context — Sangja Logistics

> CH01 산출물 · 기준: [`constitution.md`](../plan/constitution.md) §3.1, §4.1, §4.3 · 작성 2026-11-30
>
> **목표** 구조다. 현재 구현된 것은 없다. 구현 여부는 `chapter-NN` tag와 README로 판단한다.

## 1. 외부 행위자

| 행위자 | Sangja와 주고받는 것 | 이 연재에서의 형태 |
|---|---|---|
| 고객사 (merchant) | 상품 위탁, ASN, 요금 정산 | mock 데이터 |
| 판매 채널 (쇼핑몰) | 주문 생성·취소 | Commerce mock |
| 최종 소비자 | 배송 수령, 반품 요청 | 주문·반품 이벤트로만 나타난다 |
| 운송사 | 송장, 인계, 배송 추적 | Carrier mock |
| 센터 작업자·설비 | 작업 지시 수행, 스캔 | Warehouse Simulator |
| 운영자 | 정책 결정, 예외 처리 | operations console (후반) |

## 2. 물리 흐름과 데이터 피드백 루프

```mermaid
flowchart LR
  subgraph PHY[물리 세계 — Simulator]
    IN[입고] --> ST[보관] --> PK[피킹·포장] --> HO[인계]
    RET[반품] --> ST
  end
  subgraph OPS[운영 시스템]
    CMD[Command API] --> SOT[(운영 DB · 정본)]
  end
  subgraph DATA[데이터·의사결정]
    EV[이벤트·CDC] --> AN[분석·지표]
    AN --> DEC[Decision Engine]
  end
  PHY -- 스캔·완료 보고 --> CMD
  CMD -- 작업 지시 --> PHY
  SOT --> EV
  DEC -- 검증된 command (versioned proposal) --> CMD
  AN -. KPI 측정 .-> KPI[On-time · Cost/order · Productivity]
```

- **실물과 기록은 다르다.** Simulator는 실물 상태를 갖는다. 운영 DB는 그 실물에 대한 Sangja의 기록이다. 둘은 독립된 정본이다.
- **결정은 command로만 돌아온다.** Decision Engine은 운영 DB를 직접 고치지 않는다.
- **분석 경로가 멈춰도 운영은 계속된다.** 입력이 오래되면 자동화 정책은 baseline으로 되돌아간다.

## 3. 목표 논리 아키텍처

| 계층 | 구성 | 정본 |
|---|---|---|
| 운영 | OMS · IMS(Ledger) · WMS/WES · TMS-lite/RMS — 하나의 modular monolith에서 시작한다 | PostgreSQL |
| 이벤트 | Outbox → CDC → Kafka | 도메인 이벤트, raw CDC |
| 분석 | Lakehouse(Iceberg) + Trino/dbt (batch), Flink + ClickHouse (stream) | 파생 테이블 |
| 의사결정 | 예측·OR·정책 선택 | decision log |
| 실험 | Warehouse Simulator, scenario config | world state |

전체 도식은 헌법 §4.1에 있다. bounded context는 논리 경계다. 배포 단위와 1:1로 맞출 필요가 없다 (§3.1).

## 4. 단계별 도입

| 단계 | 회차 | 들어오는 것 | 정당화 조건 |
|---|---|---|---|
| V0 | 01–04 | 도메인, 가상 창고, simulator skeleton, API/DB 틀 | — |
| V1 | 05–11 | 단일 센터 트랜잭션, task lease, outbox table | broker 없이 동작해야 한다 |
| V2 | 12–15 | 이벤트 backbone, CDC, lakehouse | 팬아웃·재처리·운영 격리 요구 |
| V3 | 16–23 | 실시간 projection, 최적화 정책 (shadow부터) | 데이터 신선도 요구, baseline 대비 지표 |
| V4 | 24–27 | 다중 센터, 재고 이동, peak·장애 | 센터별 ownership 실험 |
| V5 | 28–30 | 원가 정산, what-if, 통합 데모 | — |

## 5. 물량이 늘어도 분산 시스템이 자동으로 필요하지 않은 이유

[성장 프로필](../domain/business.md#5-성장-프로필)의 계산값 (ASSUMPTION 기반 산술, MEASURED 아님). 이벤트 수는 주문당 30/33 잠정값 기준이다 (CH02에서 확정):

| | P0 | P1 | P2 |
|---|---:|---:|---:|
| 10배 순간 주문 유입 | 0.23/s | 5.2/s | 41.7/s |
| 10배 순간 이벤트 유입 (주문 기인분) | 7/s | 172/s | 1,375/s |
| 센터당 주문/일 | 1,000 | 10,000 | 30,000 |

- **처리량은 분산의 근거가 되기 어렵다.** P2 피크도 초당 주문 수십 건 규모다. 다만 단일 노드가 이를 감당한다는 것은 **아직 측정하지 않았다** (CH01-C05 `NOT_RUN`). CH03 이후 실측한다.
- **물량은 센터 수로 나뉘지만 중앙 DB는 합산을 받는다.** P2에서 주문은 P1의 10배, 센터는 3개에서 10개가 된다. 센터당 일 주문은 3배, 운영시간이 16h에서 20h로 늘어 센터당 시간당 주문은 625건에서 1,500건으로 2.4배다. 단일 운영 DB라면 10개 센터의 합산 부하를 그대로 받는다.
- **분산을 부르는 것은 다른 요구다.** 이벤트 팬아웃(소비자 수), 재처리, 분석과 운영의 격리, 데이터 신선도, 장애 격리. 이 연재는 이 요구가 실제로 생기는 회차(V2 이후)에서 도입 근거를 기록한다.
- **어려운 문제는 정합성이다.** 1초에 1건이라도 같은 재고를 두 주문이 예약하면 oversell이 생긴다. 이 문제는 시즌 2의 대상이다.
