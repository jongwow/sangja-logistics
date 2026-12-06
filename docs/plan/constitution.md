# Engineering a Logistics Company

> **데이터 엔지니어가 물류회사를 만든다면**  
> From a single order to an intelligent logistics network.  
> 연재·설계·구현·실험·집필을 위한 단일 마스터 플랜

| 항목 | 값 |
|---|---|
| 문서 상태 | v1.9 / 회사 이름 Sangja Logistics로 변경, CH01 집필 중 (이력 §13.4) |
| 기준일 | 2026-12-05 |
| 프로젝트명 | Sangja Logistics (가상 회사, ADR-0006) |
| 연재 구성 | 6개 시즌, 30편. 회사 성장 순서 (ADR-0005). 1차 완주 = 시즌 3 gate(CH16) |
| 주요 독자 | 중급 이상 데이터·백엔드·플랫폼 엔지니어, 물류 시스템 설계에 관심 있는 개발자 |
| 결과물 | 한국어 기술 연재 + 재현 가능한 단일 코드 저장소 + 설계·실험 기록 |
| 문서의 역할 | 프로젝트 헌법, 커리큘럼, 기술 설계 기준, 회차별 실행 명세, 집필 운영 매뉴얼 |

> **읽는 법:** 처음에는 1~5장과 전체 목차를 읽고, 매 회차 착수 시 해당 회차 명세(`chapters/chNN.md`)와 8~12장의 공통 운영 규칙을 함께 사용한다. 이 파일은 계획의 Source of Truth이며 실제 구현의 진실은 코드·테스트·실험 결과에 있다. 계획과 구현이 다르면 이를 숨기지 말고 변경 결정을 기록한다.

## 목차

1. [프로젝트 헌법](#1-프로젝트-헌법)
2. [가상 회사와 물류 도메인](#2-가상-회사와-물류-도메인)
3. [시스템 및 데이터 설계 기준](#3-시스템-및-데이터-설계-기준)
4. [아키텍처와 기술 도입 로드맵](#4-아키텍처와-기술-도입-로드맵)
5. [공통 시뮬레이터와 실험 설계](#5-공통-시뮬레이터와-실험-설계)
6. [전체 연재 맵](#6-전체-연재-맵)
7. [회차별 실행 명세](#7-회차별-실행-명세)
8. [저장소 및 구현 운영](#8-저장소-및-구현-운영)
9. [기술 블로그 집필 가이드](#9-기술-블로그-집필-가이드)
10. [AI 협업 프로토콜](#10-ai-협업-프로토콜)
11. [리뷰·출판·진행 관리](#11-리뷰출판진행-관리)
12. [레퍼런스와 사실 검증](#12-레퍼런스와-사실-검증)
13. [범위 관리와 변경 이력](#13-범위-관리와-변경-이력)

---

# 1. 프로젝트 헌법

## 1.1 한 문장

가상의 3PL 물류회사를 창업한 데이터 엔지니어가 주문·재고·창고 작업·출고·반품 시스템을 구축하고, 운영 데이터를 수집하고 분석하여, 피킹·인력·재고·물류 네트워크를 점진적으로 최적화하는 여정을 설계·코드·실험으로 증명한다.

## 1.2 목표와 독자 경험

- 독자가 “이 사람은 데이터 파이프라인뿐 아니라 데이터가 생성되는 업무 시스템과 그 데이터가 만드는 사업적 결과까지 이해한다”고 느낀다.
- 물류 시스템을 처음 설계하는 개발자가 도메인 모델, 시스템 경계, 데이터 계약, 오류 처리, 설계 대안을 참고해 작은 시스템을 구현할 수 있다.
- Amazon/Coupang 등 규모 있는 물류 기업의 엔지니어에게도 익숙한 문제와 실질적인 trade-off를 제공하되 그들의 비공개 시스템을 재현했다고 주장하지 않는다.
- 연재의 모든 코드가 동일한 세계관과 저장소를 공유한다. 각 회차는 이전 회차의 실제 산출물을 소비하고 다음 회차의 기반을 만든다.
- 최종적으로 운영 → 데이터 생성 → 데이터 플랫폼 → 분석·최적화 → 운영 개선의 폐루프가 동작한다.

## 1.3 핵심 차별점

일반적인 데이터 엔지니어링 포트폴리오가 `Source → Pipeline → Warehouse → Dashboard`로 끝난다면 본 프로젝트는 `Business → Physical World → Operational System → Data → Decision → Execution → Measurement`까지 이어진다.

핵심은 사용하는 기술의 개수가 아니라 다음 다섯 가지다.

1. **Domain correctness:** 물리적 실물과 논리적 재고의 차이를 이해하고 불변 조건을 지킨다.
2. **Data correctness:** 데이터의 생성 원인, 변경 이력, 지연, 중복, 품질, 복구를 설명한다.
3. **Decision quality:** 최적화가 바꾸는 의사결정과 실제 측정 지표를 연결한다.
4. **Engineering judgment:** 언제 단순한 설계를 유지하고 언제 복잡성을 받아들일지 근거를 제시한다.
5. **Reproducibility:** 독자가 같은 코드를 실행하여 결과를 확인할 수 있다.

## 1.4 난이도 및 분량

- 기본 독자: SQL, HTTP API, 트랜잭션, 메시지 큐, 기본 분산 시스템에 익숙한 경력 2~8년차 엔지니어. 도메인 지식은 처음부터 설명한다.
- 각 회차는 하나의 핵심 질문과 하나의 중심 trade-off를 갖는다. 보조 질문은 2~4개로 제한한다.
- 본문은 일반 글 10~15분, 대표(★) 글 20~30분을 목표로 한다. 일반 글은 이야기 중심으로 쓰고 세부 표·반례 목록·출처 판정은 저장소로 보낸다 (§9.1, ADR-0003). 길이가 아니라 설명의 완결성이 우선이다.
- 수학은 직관, 목적함수, 제약, 결과 해석까지. 증명·복잡한 최적화 이론은 부록으로 보낸다.
- 전체 CRUD 구현, 프레임워크 초기화, 반복적인 인프라 설정은 저장소에 둔다. 글에는 도메인, 결정, 실패 사례, 핵심 코드만 담는다.
- 각 글에 모든 종류의 벤치마크를 억지로 넣지 않는다. 도메인 편은 상태 전이 검증, 트랜잭션 편은 동시성 테스트, 최적화 편은 비교 실험으로 증거를 달리한다.

## 1.5 범위와 비목표

| 포함 | 제외 또는 모사 |
|---|---|
| 다중 고객사 이커머스 3PL | 자체 쇼핑몰, 판매 결제, 고객 추천 시스템 |
| 입고·검수·적치·재고·예약·피킹·포장·출고·반품 | 실제 로봇 제어, PLC, 자동화 설비 안전 인증 |
| 외부 주문과 배송사 연동 계약 | 실제 쇼핑몰·택배사 API 자격 증명 및 계약; mock adapter 사용 |
| 운영 대시보드와 데이터 품질 | 엔터프라이즈 BI 제품 전체 기능 |
| 수요 예측, 작업 배치, 센터 할당 | 글로벌 관세·통관, 냉장/냉동, 위험물, 의료·식품 규제 |
| 단일 센터에서 다중 센터까지 | 실시간 전국 차량 경로·라스트마일 배송 사업 |
| 주문별 기여이익 및 가상 투자 분석 | 법정 회계, 세무, 실제 계약 가격 예측 |
| 기본 접근 제어, 고객사 격리, 장애 복구 | 상용 서비스의 보안 인증 및 완전한 고가용성 보장 |

기본 SKU는 상온의 소형 상품이며 일련번호·유통기한이 필요한 상품은 기본 제외한다. Lot은 확장 가능성을 위해 모델에 포함하되 FEFO/회수 프로세스는 선택 기능이다. 실제 물류 현장 검증이 없는 프로젝트이며, 시뮬레이션을 현업 실증으로 포장하지 않는다.

## 1.6 성공 기준

- **시즌 2:** 하나의 주문이 예약부터 출고까지 실제 코드로 실행되고 중복·취소·오류 상황에서도 정의된 불변 조건을 만족한다.
- **시즌 3:** 운영 DB 위 측정 계층으로 KPI를 계산하고, 동일 workload에서 baseline과 개선 정책(동선, 배치, 묶음, 인력)을 비교해 효율과 SLA의 trade-off와 CH01 단위 경제성의 변화를 보고한다.
- **시즌 4:** 센터 추가를 시뮬레이션으로 판단하고, 여러 센터에서 비용·재고·용량·배송 약속을 고려한 센터 할당과 재고 배치를 실행한다.
- **시즌 5:** 동일한 주문의 이력이 운영 DB, 이벤트, 분석 모델에서 추적 가능하며, 실시간 운영 상태와 정합성 검증이 실행된다.
- **시즌 6:** 피크·장애 대응, 운송 추적, 시점 복원, 주문별 원가가 하나의 재현 가능한 데모로 연결된다.
- **완주(ADR-0003, ADR-0005):** 우선순위는 ① 끝까지 완주 ② 독자에게 쓸모 ③ 저자의 학습·포트폴리오다. 1차 완주는 시즌 3 gate(CH16)까지 발행하는 것이고, 시즌 4~6은 2차 목표다. 글 한 편에 쓰는 세션은 3회를 넘기지 않는다. 넘기면 범위를 줄인다.
- **출판:** 각 글에 해당 Git tag, 재현 명령, 실제 증거, 가정과 한계, 다음 글로 이어지는 연결점이 존재한다.

# 2. 가상 회사와 물류 도메인

## 2.1 Sangja Logistics

Sangja Logistics는 중소 이커머스 고객사의 상품을 위탁 받아 보관하고 주문이 발생하면 출고를 대행하는 풀필먼트 회사다. 상품의 소유자는 고객사이며 Sangja는 보관·작업·운송 연계 서비스에 대해 요금을 받는다. 배송 실행은 외부 운송사에 위탁한다.

초기 회사는 수도권의 단일 물류센터 `FC-ICN-01`을 운영한다. 성장기에는 수도권 및 중부·남부의 가상 센터를 추가한다. 센터 이름과 지리적 위치는 모두 가상이며 실제 시설 데이터가 아니다.

## 2.2 성장 시나리오와 부하 프로필

아래는 설계 및 synthetic workload에 사용하는 가정값이다. 업계 평균이나 실측 성능이 아니며 실제 코드 벤치마크는 별도로 보고한다.

| 항목 | P0 / Launch | P1 / Growth | P2 / Network |
|---|---:|---:|---:|
| 센터 | 1 | 3 | 10 |
| 일 주문 | 1,000 | 30,000 | 300,000 |
| 활성 SKU (전사 합계) | 2,000 | 50,000 | 200,000 |
| 고객사 | 10 | 100 | 1,000 |
| 주문당 상품 라인 평균 | 2 | 2 | 2 |
| 주문당 이벤트 목표(입고 등 별도, **잠정** — CH02 이벤트 카탈로그에서 확정) | 약 30 | 약 33 | 약 33 |
| 일 이벤트 대략 | 30,000 | 1,000,000 | 10,000,000 |
| 운영 시간 가정 | 12h | 16h | 20h |
| 평균 주문 유입(운영 시간 기준) | 0.023/s | 0.52/s | 4.17/s |
| 10배 순간 유입 가정 | 0.23/s | 5.2/s | 41.7/s |

이벤트는 주문 수 외에 작업·입고·재고 조정 등에서도 발생하므로 실제 생성된 이벤트 수를 별도 집계한다. 낮은 평균 TPS를 과장하지 않는다. Kafka나 분산 구조의 도입은 팬아웃, 재처리, 운영 격리, 데이터 신선도 등 실제 요구로 정당화한다. P2 전체를 개인 노트북에서 실시간으로 재현할 의무는 없다. 샘플링과 축소 모형, 부하 재생을 구별하고 결과에 명시한다.

## 2.3 물리적 프로세스

```mermaid
flowchart LR
  A[입고 예정 ASN] --> B[도착 및 검수]
  B --> C[적치]
  C --> D[보관]
  E[외부 주문] --> F[예약 및 출고 센터 결정]
  D --> F
  F --> G[피킹]
  G --> H[포장]
  H --> I[출고 대기]
  I --> J[운송사 인계]
  J --> K[배송 완료]
  K --> L[반품 요청]
  L --> M[반품 검수]
  M -->|판매 가능| D
  M -->|파손 등| N[격리 또는 폐기]
```

- ASN(Advance Shipping Notice): 고객사가 입고 예정 상품·수량을 알려주는 문서.
- Putaway: 검수 후 상품을 보관 위치에 옮기는 작업.
- Replenishment: 예비 보관 구역에서 피킹 구역으로 재고를 보충하는 작업. 시즌 4 이후 선택 확장.
- Picking/Packing: 상품 수집 및 포장. 작업 단위와 주문 단위가 반드시 일치하지 않는다.
- Handover: 운송사 인계 확인. 송장 발급과 물리적 출고는 다른 사건이다.
- Return: 기존 주문과 연결된 반환, 검수, 처리 결정. 반품 요청만으로 재고를 증가시키지 않는다.

## 2.4 공통 식별자와 엔티티

| 엔티티 | Grain / 식별 | 핵심 속성 |
|---|---|---|
| Tenant | tenant_id | 고객사, 계약, 정책 |
| SKU | tenant_id + sku_id | 바코드, 치수·무게, 보관 속성 |
| Warehouse | warehouse_id | 위치, 운영 시간, 용량 |
| Location | warehouse_id + location_id | zone, aisle, 좌표, 부피 제한 |
| ASN / Receipt | receipt_id, receipt_line_id | 예정·실제 수량, 검수 결과 |
| Order / OrderLine | order_id, order_line_id | tenant, external_order_id, promised_ship_at, 수량 |
| Reservation | reservation_id | order_line, 센터, 위치 또는 재고 버킷, 수량, 상태 |
| InventoryBucket | tenant + warehouse + location + sku + lot + status | 수량, version |
| InventoryTransaction | transaction_id / entry_id | 이동 전후 버킷, 수량, 원인, 시각 |
| Task | task_id | 종류, 의존성, 대상, 상태, lease, attempt |
| Worker / Station | worker_id / station_id | 가용 여부, 작업 종류, 용량 |
| Tote / Parcel | tote_id / parcel_id | 물리적 컨테이너, 상품 목록 |
| Shipment | shipment_id | parcel, carrier, tracking_no, 상태 |
| Return / ReturnLine | return_id, return_line_id | 원주문·상품, 검수 등급, disposition |
| Decision | decision_id | 정책 버전, 입력 스냅샷, 선택, 이유 |
| CostEntry | cost_entry_id | 비용 종류, 금액, 배부 근거, 주문/기간 참조 |

식별자는 UUID 또는 단일 생성 정책을 사용한다. 외부 주문 식별자의 고유 범위는 `(tenant_id, source_system, external_order_id)`다. 테넌트별 SKU는 다른 고객사 SKU와 섞이지 않는다. Lot이 없는 재고는 명시적인 sentinel 또는 NULL-safe unique 정책을 사용하고 두 방식을 혼용하지 않는다.

## 2.5 상태 머신 초안

| 객체 | 주요 상태 | 예외 |
|---|---|---|
| Order | RECEIVED → RESERVED → FULFILLING → SHIPPED | REJECTED, CANCELLED, EXCEPTION |
| Reservation | ACTIVE → CONSUMED | RELEASED, EXPIRED |
| Inventory | RECEIVING → AVAILABLE → RESERVED → PICKING → PACKED → SHIPPED(외부) | QUARANTINED, DAMAGED, DISPOSED(외부) |
| Task | READY → LEASED → IN_PROGRESS → COMPLETED | RETRY_WAIT, FAILED, CANCELLED |
| Shipment | CREATED → LABEL_CREATED → HANDED_OVER → IN_TRANSIT → DELIVERED | UNKNOWN, EXCEPTION |
| Return | REQUESTED → RECEIVED → INSPECTED → DISPOSITIONED | REJECTED, EXCEPTION |

이 표는 논리적 기본 모델이며 상태 이름은 Chapter 03/05/08에서 확정한다. 주문 전체 상태는 여러 라인과 shipment의 파생 요약일 수 있다. `SHIPPED`/`DISPOSED`는 센터 내 실물 수량이 아니라 외부 경계로 이동한 상태이며, 운영 재고 잔액에 포함하지 않는다. `PICKING`의 정확한 물리적 의미(스캔 완료 후 tote로 이동 등)는 Chapter 05에서 명시한다. 예약과 피킹을 별도 축으로 모델링하는 대안도 설명하되 기본 구현은 상호 배타적 버킷 상태로 단순화한다.

## 2.6 공통 도메인 불변 조건

- INV-01: 센터 내 모든 재고 버킷 수량은 음수가 될 수 없다.
- INV-02: 내부 재고 이동은 동일 tenant/SKU/lot의 수량 합을 보존한다. 입고·인계·폐기·승인된 조정만 경계를 넘는다.
- INV-03: 원장과 잔액은 동일한 트랜잭션에서 변경되고 검증 가능한 스냅샷 기준으로 일치한다.
- INV-04: 같은 예약 수량을 두 주문이 소비할 수 없다. 주문 라인 예약량의 합은 주문량을 초과할 수 없다.
- INV-05: 동일한 business idempotency key로 물리적 출고 확정·재고 차감이 중복 반영되지 않는다.
- INV-06: 이미 피킹되거나 포장된 주문의 취소는 실제 역작업/검수 없이 AVAILABLE로 복원하지 않는다.
- INV-07: tenant 간 재고·주문·작업·비용 데이터의 교차 참조를 허용하지 않는다.
- INV-08: 작업 완료는 유효한 lease/fencing token 및 상태 전이 조건을 만족해야 한다. 물리 작업 자체의 중복은 별도 확인 절차로 처리한다.
- INV-09: 반품 재입고는 실제 수령 및 검수에 기반하며 원주문 허용 수량을 초과하지 않는다.
- INV-10: 데이터 플랫폼과 최적화 엔진은 재고 원장을 직접 수정하지 않는다. 운영 command API만 권한을 가진다.

## 2.7 물류회사의 목표 지표

| 지표 | 정의 | 주의 |
|---|---|---|
| On-time ship rate | 약속 출고 시각(`promised_ship_by`, 수락 시 확정)까지 마지막 parcel까지 인계된 주문 / 해당 기간 출고 약속 도래 주문 | 약속은 수락 시 고정, 사후 분모 제외 금지. 미출고도 분모 포함. 주문 단위. 기간 귀속은 `promised_ship_by`의 KST 날짜. 취소는 모두 분모 제외 — 약속 시각 이후 취소도 빠지는 한계가 있어 취소 건수를 함께 보고 (ADR-0002) |
| Promise deferral rate | 15:00 이전 수락 주문 중 당일 약속을 받지 못한 주문 / 15:00 이전 수락 주문 | 비영업일 수락도 분모 포함. 사유 4종: 고객사 미입고(고객사 귀책) / Sangja 재고 오차·용량 부족(Sangja 귀책) / 비영업일 (ADR-0002) |
| Order cycle time | 주문 접수 → 마지막 parcel 인계 시간 | p50/p95, 미완료 주문 별도 보고 |
| Throughput | 단위 시간당 인계 완료 주문/라인 | 주문·라인·개수 단위 구분 |
| Picking productivity | 완료 피킹 라인 / 실제 피킹 노동시간 | 재작업 및 이동 포함 정책 명시 |
| Pick travel distance | 피킹 완료까지 이동 거리 합 / 라인 수 | graph 거리이며 실측 아님 |
| Inventory accuracy | 실사 기준 일치 버킷 / 실사 대상 버킷 (버킷 = SKU × location) | 수량 차이 지표도 함께 보고. lot은 lot 관리 상품 도입 시 재검토 (ADR-0002) |
| Backlog | 미완료 작업/주문 수 및 연령 | 작업 단계, 약속 시각별 분리 |
| Data freshness | 관측 시각 - 최신 반영 원천 이벤트 시각 | 이벤트 지연·source lag 분리 |
| Cost per order | 해당 범위 운영 비용 / 해당 기간 주문 | 분모 및 비용 범위를 고정 |
| Contribution margin | 순매출 - 해당 주문 귀속 변동비 | 고정비/설비 감가상각 별도 |

기본 가상 SLA: 주문 수락 시점에 영업일·센터 용량·재고를 판정해 출고 약속 `promised_ship_by`를 확정하고 이후 바꾸지 않는다. 15:00 KST 이전 수락이고 조건을 충족하면 당일 20:00 인계, 아니면 다음 가능 영업일 20:00이다 (ADR-0001, KPI 정의 보완 ADR-0002). 배송 완료 약속은 mock carrier 별도로 계산한다. 실제 SLA와 혼동하지 않는다. 운영 이벤트의 `occurred_at`은 UTC로 저장하고 업무 일자/마감 계산은 `Asia/Seoul`을 사용한다.

# 3. 시스템 및 데이터 설계 기준

## 3.1 시스템 경계와 Source of Truth

| 영역 | 책임 | 정본 |
|---|---|---|
| Order / OMS | 주문 접수, 약속, 취소 요청, 상태 요약 | order, order_line |
| Inventory / IMS | 예약, 버킷 잔액, 수량 이동과 조정 | inventory_ledger + inventory_balance (동일 트랜잭션) |
| Warehouse / WMS | 입고, 위치, 피킹·포장 workflow | receipt, location, fulfillment records |
| Execution / WES | 작업 생성·할당·lease·재시도 | task, task_attempt |
| Transport / TMS-lite | 송장 요청, 인계, 배송 이벤트 | shipment, tracking_event |
| Return / RMS | 반품 수령·검수·처리 | return records |
| Simulator | 가상 실물·작업자·설비·시계 | 자체 world state; 운영 DB와 독립 |
| Data Platform | 분석·재처리·지표·이력 | raw CDC 및 도메인 이벤트, 파생 테이블 |
| Decision Engine | 추천·제약조건 최적화·정책 선택 | decision log; 적용은 command API |

위 영역은 논리적인 bounded context이다. 독립 배포 서비스와 일대일로 매칭할 필요 없다. V1은 modular monolith로 시작하고 모듈 간 공개 interface를 통해 호출한다. V4에서도 실제 장애 격리나 확장 필요가 없는 서비스 분리는 하지 않는다.

## 3.2 Command / query 계약

예상 command: `ReceiveOrder`, `ReserveInventory`, `ReleaseReservation`, `ReceiveGoods`, `Putaway`, `CreateTask`, `ClaimTask`, `ConfirmPick`, `ConfirmPack`, `RequestLabel`, `ConfirmHandover`, `ReceiveReturn`, `InspectReturn`, `ApplyDecision`.

- 모든 변경 요청은 호출자의 tenant와 권한을 서버에서 확인한다. payload에 있는 tenant를 신뢰하지 않는다.
- 외부 요청은 idempotency key와 payload fingerprint를 보존한다. 동일 key/동일 payload는 기존 결과, 동일 key/다른 payload는 conflict 처리한다.
- 명령의 적용 결과와 조회용 projection의 지연을 구별한다. stale analytics 상태로 재고를 예약하지 않는다.
- API 오류는 retriable, non-retriable, unknown outcome으로 분류한다. 외부 API 타임아웃은 성공 여부 불명이지 무조건 실패가 아니다.
- 인증은 개발용 API key/tenant-scoped identity 정도로 시작하고 production 보안 완성으로 주장하지 않는다.

## 3.3 Inventory Ledger + Balance

재고 거래의 헤더와 이동 entry를 분리할 수 있다. 내부 이동은 source bucket 감소 + destination bucket 증가, 외부 입출고는 명시적 boundary 계정과 연결한다. `quantity > 0`인 이동 entry를 사용하고 방향으로 의미를 표현한다. DB에 저장하는 세부 DDL은 Chapter 05에서 확정한다.

```text
inventory_transaction(transaction_id, tenant_id, business_key, reason,
                      reference_type, reference_id, occurred_at, recorded_at)
inventory_entry(entry_id, transaction_id, sku_id, lot_id,
                from_bucket_or_boundary, to_bucket_or_boundary, quantity)
inventory_balance(bucket_key, quantity, version, updated_at)
```

원장 insert, 조건부 balance update, reservation 상태 변경, outbox insert는 관련 command의 단일 DB 트랜잭션으로 묶는다. 멀티 SKU 예약은 정렬된 lock 순서와 명시된 all-or-nothing 정책으로 처리한다. 초기에는 단일 센터·단일 DB이므로 로컬 트랜잭션을 우선한다. 물리적 오류는 과거 원장을 수정하지 않고 검수·조정 거래로 남긴다.

## 3.4 도메인 이벤트 계약

다음은 제안 schema이며 Chapter 12에서 버전 1을 확정한다.

```json
{
  "event_id": "019-example-uuid",
  "event_type": "InventoryReserved",
  "schema_version": 1,
  "tenant_id": "TENANT-001",
  "aggregate_type": "reservation",
  "aggregate_id": "RES-001",
  "aggregate_version": 1,
  "occurred_at": "2026-01-05T00:00:00Z",
  "recorded_at": "2026-01-05T00:00:01Z",
  "correlation_id": "ORD-001",
  "causation_id": "CMD-001",
  "warehouse_id": "FC-ICN-01",
  "payload": {"order_line_id":"LINE-001","sku_id":"SKU-001","quantity":2}
}
```

- `event_id`는 재전송 시 유지한다. 서로 다른 합법적인 이벤트가 같은 주문 ID를 가질 수 있으므로 주문 ID를 중복 제거 키로 사용하지 않는다.
- `aggregate_version`은 aggregate 단위 순서/누락 감지에 사용한다. 전역 순서를 약속하지 않는다.
- 하나의 트랜잭션에 여러 이벤트가 필요하면 event sequence 또는 각 aggregate의 명확한 version 규칙을 정한다.
- CDC envelope에는 DB transaction/LSN 등 원천 위치를 유지한다. CDC row change와 업무 이벤트를 동등한 사실로 이중 집계하지 않는다.
- `occurred_at`(업무 발생), `recorded_at`(원천 기록), `ingested_at`(파이프라인 수집), `processed_at`(파생 처리)를 구별한다.
- 배송 주소, 전화번호, 실제 사람 이름은 분석 이벤트에서 제거하거나 합성 데이터만 사용한다.

| 이벤트 예시 | key 후보 | 사용처 |
|---|---|---|
| OrderReceived, OrderCancelled | tenant + order | 주문 흐름, SLA |
| GoodsReceived, InventoryMoved, InventoryAdjusted | tenant + inventory aggregate | 원장 감사, 재고 projection |
| InventoryReserved, ReservationReleased | tenant + reservation | 주문 예약 분석 |
| TaskCreated, TaskClaimed, TaskCompleted, TaskFailed | tenant + task | 생산성, 병목 |
| ParcelPacked, ShipmentHandedOver | tenant + shipment/parcel | 출고 추적 |
| TrackingUpdated, ReturnInspected | tenant + shipment/return | 배송·반품 분석 |
| DecisionProposed, DecisionApplied, DecisionRejected | tenant + decision | 최적화 효과 및 감사 |

Kafka key는 도메인별 순서 요구에서 출발한다. warehouse 하나를 전부 동일 partition에 몰아넣는 방식과 SKU별 key의 hot key 위험을 비교한다. 재고 이동의 source/destination 다중 키 정합성은 운영 DB에 맡기고 스트림은 검증 가능한 projection으로 유지한다.

## 3.5 분석 모델 및 데이터 품질

| 모델 | Grain | 핵심 지표/용도 |
|---|---|---|
| dim_tenant, dim_sku, dim_warehouse, dim_location | 엔티티 또는 변경 버전 | 속성 조인, SCD2 필요성 비교 |
| fct_order_line | 주문 라인 1건 | 주문량, 예약·취소 수량 |
| fct_inventory_movement | inventory entry 1건 | 재고 증감 및 이동 |
| fct_inventory_snapshot | 기준 시각 + bucket | 시점별 재고, reconciliation |
| fct_task_attempt | 작업 시도 1건 | 재시도, 작업 소요, 생산성 |
| fct_shipment | shipment 1건 | 인계, 배송, 운송 비용 |
| fct_tracking_event | 정규화 배송 이벤트 1건 | 배송 타임라인 |
| fct_return_line | 반품 라인 1건 | 반품율, 회수 가치 |
| fct_decision | decision 1건 | 입력·정책 버전, 적용·결과 연결 |
| fct_cost_entry | 비용 항목 1건 | 귀속 및 배부 |
| mart_order_profitability | 주문 1건 + 정산 기준 | 매출, 변동원가, 공헌이익 |

Bronze는 원천에 충실하고 immutable append 중심, Silver는 schema 정규화·중복 제거·이력 관리, Gold는 명확한 grain의 fact/dimension 및 mart로 정의한다. 명칭을 채택하는 이유와 작은 규모에서 층을 줄일 수 있는 대안을 설명한다.

품질 규칙: unique key, not null, FK/관계, accepted values, 수량 보존, 원천 대비 count/sum, partition coverage, late event ratio, freshness. 기준 시점/원천 offset을 맞춘 후 비교한다. 오류는 조용히 버리지 않고 quarantine 또는 명시적 보정 흐름으로 보낸다.

## 3.6 비기능 요구사항 및 안전장치

| 항목 | 초기 목표(실험용, 보장 아님) |
|---|---|
| 주문 접수 API | 로컬 smoke workload에서 p95 300ms 이하 목표; 환경 명시 |
| 원자적 재고 예약 | 동시 요청 100개에서 oversell 0건 |
| 이벤트 재전송 | 주입된 중복에 대해 업무 효과 중복 0건 |
| 운영 대시보드 신선도 | steady profile에서 p95 10초 목표; 장애 시 stale 표기 |
| 복구 | 정해진 장애 시나리오에서 손실·중복·복구시간 측정 |
| 가용성 | 실제 99.99%를 주장하지 않음; single-node 개발 환경과 배포 설계 구별 |
| 데이터 보안 | tenant 격리 테스트, 합성 데이터, secret 미커밋 |
| 최적화 | hard constraint 위반 0건; SLA/안전 proxy 악화 시 자동 적용 제한 |

관측성은 trace/correlation ID, API latency/error, DB lock 및 connection, consumer lag, watermark lag, DLQ 수, 작업 backlog/age, decision rejection을 최소 수집 대상으로 한다. 실제 사람이 운영한다면 안전·휴게·숙련도·법규가 hard constraints에 포함되어야 하며 속도 최적화가 이를 무시해서는 안 된다.

# 4. 아키텍처와 기술 도입 로드맵

## 4.1 목표 논리 구조

```mermaid
flowchart TB
  E[Commerce mock / 외부 주문] --> API[Command & Query API]
  SIM[Warehouse Simulator / physical state] <-->|작업 지시, 스캔, 인계 결과| API
  subgraph OPS[Operational system]
    API --> OMS[OMS]
    OMS --> IMS[IMS / Ledger]
    OMS --> WMS[WMS / WES]
    WMS --> TMS[TMS-lite / RMS]
    OMS --> DB[(PostgreSQL)]
    IMS --> DB
    WMS --> DB
    TMS --> DB
  end
  DB --> CDC[Outbox CDC / Raw CDC]
  CDC --> K[Kafka]
  K --> F[Flink / stream projections]
  K --> L[Lakehouse ingestion]
  L --> I[(Iceberg on object storage)]
  I --> B[Trino / dbt / scheduled transforms]
  F --> O[(ClickHouse)]
  B --> D[Analytics / profitability]
  O --> D
  D --> DE[Decision Engine / forecasting / OR]
  DE -->|versioned proposal, validated command| API
  I --> S[Scenario & simulation inputs]
  S --> SIM
  TMS --> C[Carrier mock]
```

운영 변경과 분석 경로를 분리한다. 운영 DB가 데이터 플랫폼을 사용할 수 없다는 이유로 즉시 멈춰서는 안 되며, 자동화 정책이 오래된 입력을 사용하면 baseline으로 되돌린다. Lakehouse ingestion의 connector 또는 batch consumer는 실제 호환성을 검증한 후 결정한다.

## 4.2 기술 선택 및 도입 기준

| 기술 | 도입 회차 | 목적 / 선택 근거 | 대안 |
|---|---|---|---|
| Kotlin + Spring Boot | 03~ | 트랜잭션 중심 운영 서비스, modular monolith | Java, Python |
| PostgreSQL | 03~ | 원자적 재고 변경, 제약, 동시성 | 다른 RDBMS |
| Python + SimPy | 04~ | discrete event simulation, 알고리즘·실험 | 자체 event loop |
| React + Canvas/SVG | 04 선택 | 최소 시각화·운영 콘솔 | 정적 SVG, CLI |
| Kafka | 20~ | 팬아웃·retention·replay | DB polling, queue |
| Debezium | 21~ | WAL CDC 및 outbox relay | polling publisher |
| JSON Schema (registry 선택) | 20~ | 버전 관리와 계약 검증 | Avro, Protobuf |
| Iceberg + S3-compatible storage | 22~ | 분석 스냅샷·스키마 진화 | Parquet 단독 |
| Trino + catalog | 22~ | lakehouse 조회 | DuckDB, Spark |
| dbt + Airflow | 12~ | SQL 모델·스케줄·재처리 | SQL scripts, cron |
| Flink | 23~ | stateful event-time projection | consumer + SQL |
| ClickHouse | 23~ | 분석용 실시간 집계 조회 | PostgreSQL, Pinot |
| OR-Tools | 13~15 | 제약 최적화가 필요한 문제 | 단순 heuristic, exact small-case solver |
| LightGBM | 16 선택 | 계절성 baseline 대비 예측 개선 검증 | seasonal naive, Poisson/regression |
| OpenTelemetry + Grafana | 08부터 점진 | 관측성, trace·metrics | 로그+간단 지표 |
| Docker Compose | 03~ | 재현 가능한 로컬 프로필 | 네이티브 실행 |

선정은 제안이며 버전·라이선스·이미지 지원·connector 호환성은 구현 시점 공식 문서 및 smoke test로 검증한다. S3-compatible storage는 MinIO를 초기 후보로 두되 배포 조건이 맞지 않으면 대체한다. Iceberg catalog는 로컬 REST catalog 등 실제 검증된 구성을 선택한다. Java/Python 버전 및 컨테이너 image digest/tag는 lock 기록으로 남긴다. Kafka, Flink, Iceberg 등을 한 번에 띄우는 것을 성공 기준으로 삼지 않는다.

## 4.3 단계별 아키텍처

- V0 (01~04): 도메인, 가상 창고, 시뮬레이터 skeleton, 운영 API/DB 기본 틀. 작업 완료는 mock 또는 최소 command interface.
- V1 (05~11): 한 센터의 실제 논리 운영. DB 트랜잭션, task lease, 외부 API adapter, outbox table. 메시지 broker 없이도 동작.
- V2 (12~16): 한 센터의 측정과 최적화. 운영 DB 복제본 위 dbt 마트, 피킹·slotting·batching·인력 계획. 메시지 broker 없이 동작. 추천은 shadow부터.
- V3 (17~19): 다중 센터. 투자 simulation, 센터 할당, 재고 배치. 초기 단일 DB 구조를 유지해도 센터별 ownership과 경쟁 조건을 실험할 수 있다.
- V4 (20~25): 이벤트 backbone, CDC, lakehouse 이전, 실시간 운영 projection과 backpressure, 데이터 품질. 기존 운영 command와 무관하게 분석 프로필을 켜고 끌 수 있음.
- V5 (26~30): peak·장애, 운송 추적, 시점 복원·재처리, 비용 정산, end-to-end 통합 데모와 회고.

# 5. 공통 시뮬레이터와 실험 설계

## 5.1 시뮬레이터를 별도 세계로 유지하는 이유

운영 DB의 값이 언제나 실물의 진실이라면 재고 불일치나 오스캔, 물리적인 병목을 실험할 수 없다. 시뮬레이터는 독립 physical state를 갖는다. 운영 시스템이 지시하고 시뮬레이터가 실제 행동을 수행한 뒤 관측 결과를 돌려준다. 시뮬레이터는 운영 DB를 직접 수정하지 않는다.

```mermaid
sequenceDiagram
  participant W as Workload generator
  participant O as Operational API
  participant S as Simulator
  participant D as Decision engine
  W->>O: Order command
  O->>S: Task assignment (lease)
  S->>S: Walk / scan / physical movement
  S->>O: Task outcome / scan result
  O-->>D: Operational data via projection
  D->>O: Versioned recommendation
  O-->>D: Accepted / rejected
```

두 실행 모드를 명확히 구별한다.

1. `sim-fast`: 가상 시간 이산 사건 실행. 정책과 물리적 운영 결과 비교용. 동일한 도메인 규칙/command adapter를 사용하되 모든 infra를 필요로 하지 않는다.
2. `sim-integrated`: 실제 HTTP/DB/메시지/분석 경로를 포함한 통합 실행. 논리 이벤트 시각과 실제 처리 시각을 구분하고 Kafka lag/API latency 등 wall-clock 성능은 이 모드에서만 측정한다.

fast 모드가 통합 경로와 완전히 동일하다고 가정하지 않는다. 공통 시나리오의 계약·불변 조건을 양쪽에서 검증한다. 미리 생성한 외생 주문 이력과 난수 stream을 정책 간 공유해 paired comparison을 수행한다. 실행 중 발생한 내생 이벤트는 정책별로 달라질 수 있다.

## 5.2 초기 가상 창고 및 workload 설정

아래 숫자는 초기 실험용 파라미터이며 실제 물류센터의 평균을 뜻하지 않는다. 현실성은 회차별 공개 자료와 민감도 분석으로 개선한다.

```yaml
scenario: normal-day-v1
seed: 42
timezone: Asia/Seoul
warehouse:
  id: FC-ICN-01
  aisles: 8
  bays_per_aisle: 20
  levels: 3
  bins_per_level: 5
  bay_spacing_m: 1.5
  cross_aisles: 2
  packing_stations: 4
  outbound_docks: 2
workforce:
  pickers: 12
  packers: 6
  receiving_workers: 3
  walking_speed_mps: 1.0
  pick_seconds_per_line: [8, 20]
  pack_seconds_per_order: [25, 60]
orders:
  expected_daily_orders: 1000
  mean_lines: 2
  max_lines: 8
  sku_popularity: zipf
  active_skus: 2000
  business_cutoff: '15:00'
  promised_handover: '20:00'
faults:
  duplicate_scan_probability: 0.005
  scan_missing_probability: 0.002
  physical_damage_probability: 0.001
```

480개 bay-level(8×20×3)만으로는 2,000개 SKU의 단일 SKU/bin 가정과 맞지 않으므로 하나의 bay-level에 5개의 bin을 두고 location ID를 bin 단위로 정의한다(총 2,400 bins). SKU별 용량, 입고량, multi-location 허용, 보관 가능 여부를 검증한다. packing station 4개에 packer 6명은 교대·대기 또는 공동 작업 규칙을 명시해야 하며 기본 모델은 동시 작업 station 최대 4명으로 제한한다. 파라미터는 Chapter 04에서 재검토한다.

## 5.3 표준 시나리오

| ID | 상황 | 검증 대상 |
|---|---|---|
| S00 | golden order: 단일 SKU 2개, 정상 출고 | 전 과정 연결 및 수량 보존 |
| S01 | 정상 하루 + 시간대별 주문량 + SKU 편중 | 일반 운영 baseline |
| S02 | 마지막 재고 1개에 동시 예약 요청 | 동시성·oversell |
| S03 | 중복 주문, scan, callback, timeout 후 재시도 | 멱등성·unknown outcome |
| S04 | 예약 후 취소, 피킹 도중 취소, 포장 후 취소 | 상태별 보상 및 수량 정합성 |
| S05 | 파손·누락·잘못된 위치 scan | 실사·예외 처리 |
| S06 | 프로모션 급증, 특정 SKU hot key | backlog, capacity, partition skew |
| S07 | packing station/worker 가용성 감소 | 병목·정책 fallback |
| S08 | consumer 중단, 중복/late/out-of-order event | 복구·재처리·projection 정합성 |
| S09 | 센터 재고 부족/센터 장애/운송 지연 | 다중 센터 할당과 SLA |
| S10 | 복수 주문·배송·반품·비용 보정 | grain, 정산, 비용 reconciliation |
| S11 | layout, 인력, 설비 변경, 수요 불확실성 | 투자 비교·민감도 |

`S00`의 고정 fixture는 tenant 1, SKU A 100개 중 2개 주문, 고정 location 및 배송사를 사용한다. 인계 전 AVAILABLE 98 + PACKED 2 = 실물 100, 인계 후 센터 실물 98 및 원장 외부 이동 2로 검증한다. 반품으로 확장할 때 검수 완료 후 정상 수량만 복원한다.

## 5.4 실험 표준

- 가설: 예를 들어 batch picking이 거리/라인을 낮추지만 batching delay가 출고 SLA를 악화할 수 있다.
- baseline: 현재 운영 가능한 단순 정책. 임의로 비정상적이고 열등한 정책을 만들어 비교하지 않는다.
- 독립 변수: 한 번에 바꾸는 정책/파라미터. 통제 변수: 주문 stream, layout, worker/station capacity, 난수 seed, 처리 규칙.
- 결과: primary metric, guardrail, runtime, infeasible/timeout count, 미완료 물량을 함께 기록한다.
- stochastic experiment: 작은 실험은 5개 paired seed로 시작, 대표 글은 가능하면 20개 이상으로 확대. seed별 원자료, 평균·중앙값·분산 또는 신뢰구간과 계산 방법을 제시한다. 표본이 작으면 통계적 확신을 과장하지 않는다.
- 종료 조건: 고정 시간의 backlog 포함 결과와 drain-until-completion 결과를 구분한다. warm-up·초기 재고·운영 시간·cutoff를 기록한다.
- 성능 실험: CPU architecture, RAM, OS, 버전, 실행 프로필, 데이터 크기, 반복 횟수, warm-up, p50/p95/p99 계산 대상을 기록한다.
- 측정값이 없으면 `NOT_RUN`; 실패하면 `FAILED`; 추정은 `ESTIMATE`; 실제 실행 결과는 `MEASURED_LOCAL`; simulation 결과는 `SIMULATED`. 숫자를 채우기 위해 발명하지 않는다.

## 5.5 실험 manifest 예시

```yaml
experiment_id: CH15-E01
status: NOT_RUN
commit: null
scenario: S01
scenario_version: 1
seeds: [11, 23, 42, 73, 101]
mode: sim-fast
baseline: fifo_single_order
candidate: constrained_batch
primary_metric: travel_m_per_line
guardrails: [on_time_ship_rate, order_cycle_time_p95, unfulfilled_orders]
artifacts: []
limitations: [synthetic_workload, simplified_worker_behavior]
```

결과 저장 경로는 `benchmarks/results/ch15/CH15-E01/`를 기본으로 한다. 설정 파일과 원자료 CSV/JSON, 그래프 생성 코드, 결과 요약을 함께 둔다. 거대한 원자료는 재생성 명령과 checksum만 커밋할 수 있다.

# 6. 전체 연재 맵

회차 순서는 회사의 성장 단계(P0 Launch, P1 Growth, P2 Network)를 따른다. 단계별 회사 상황과 터진 문제는 [growth-narrative.md](growth-narrative.md)에 있고, 글의 Hook은 거기서 시작한다. 2026-12-05에 기술 계층 순서에서 성장 순서로 회차를 재배열했다 (ADR-0005).

| 시즌 | 회차 | 핵심 결과물 | 종료 gate |
|---|---|---|---|
| 1. 물류회사를 설계하다 (P0 전) | 01~04 | 도메인 맵, 요구사항, 가상 창고, simulator | S00 fixture와 S01 workload 재생 가능 |
| 2. 물류센터를 움직이는 시스템 (P0) | 05~11 | OMS/IMS/WMS/WES/TMS-lite/RMS | 실제 API를 통해 정상 주문 출고·반품, 오류 복구 |
| 3. 데이터로 흑자를 만들다 (P0) | 12~16 | KPI 마트, picking, slotting, batching, forecasting | 동일 workload에서 baseline과 정책 비교, CH01 손익 재계산 (1차 완주) |
| 4. 물류센터를 늘리다 (P0에서 P1) | 17~19 | 투자 simulation, allocation, placement | 다중 센터 시나리오에서 할당·배치 실행 |
| 5. 물류 데이터 플랫폼을 구축하다 (P1) | 20~25 | event backbone, CDC, lakehouse, streaming, control, quality | source→mart 추적, 실시간 projection, 오류 탐지와 복구 |
| 6. 데이터로 네트워크를 운영하다 (P2) | 26~30 | peak·장애, tracking, replay, 원가, 통합 | 재현 가능한 데모, 결과·한계 공개 |

## 6.1 의존성 맵

```mermaid
flowchart LR
  A[01~04 Domain / Sim] --> B[05~11 Operational]
  A --> C[12~16 Measure / Optimize]
  B --> C
  B --> D[17~19 Multi-center]
  C --> D
  B --> E[20~25 Data platform]
  C --> E
  D --> E
  D --> F[26~30 Network / Decisions]
  E --> F
```

정상 발행 순서는 01~30이다(2026-12-05 성장 순서로 번호를 다시 매겼다, ADR-0005). 구현 spike는 순서와 무관하게 진행할 수 있지만 발행 시점의 tag에 미완료 미래 기능을 필수 의존성으로 두지 않는다. 아래 회차 명세의 `선행`은 핵심 의존성을 나타내며 나머지 이전 회차의 누적 구현도 함께 사용한다.

# 7. 회차별 실행 명세

각 회차의 설계는 초기 가설이며 구현 전에 공식 문서와 실제 실험으로 검증한다. `완료 기준`은 발행 전 확인할 gate다. 실험 수치가 아직 없는 것은 정상이다. 아래 제안은 모두 미구현 상태이며 완료로 간주하지 않는다.

회차 명세는 `chapters/chNN.md` 에 회차별로 분리되어 있다. 회차 작업 시 이 헌법과 해당 회차 파일 하나만 읽는다.


**Season 1 — 물류회사를 설계하다 (P0 전)**

- [CH01. 데이터 엔지니어가 물류회사를 창업한다면](chapters/ch01.md)
- [CH02. 주문 하나가 고객에게 도착하기까지](chapters/ch02.md)
- [CH03. 물류센터를 데이터로 표현한다는 것](chapters/ch03.md)
- [CH04. 물류센터의 가상 세계를 만들어보자](chapters/ch04.md)

**Season 2 — 물류센터를 움직이는 시스템 (P0)**

- [CH05. 재고 100개는 정말 100개일까? ★](chapters/ch05.md)
- [CH06. 마지막 상품 하나를 두 사람이 주문했다 ★](chapters/ch06.md)
- [CH07. 입고된 상품은 어디에 보관해야 할까?](chapters/ch07.md)
- [CH08. 주문을 물류 작업으로 변환하는 시스템](chapters/ch08.md)
- [CH09. 물류센터의 작업 스케줄러를 만들다](chapters/ch09.md)
- [CH10. 상품이 두 번 출고되지 않도록 설계하기 ★](chapters/ch10.md)
- [CH11. 반품된 상품은 다시 재고가 될 수 있을까?](chapters/ch11.md)

**Season 3 — 데이터로 흑자를 만들다 (P0)**

- [CH12. 우리 센터는 지금 얼마나 잘하고 있을까?](chapters/ch12.md)
- [CH13. 작업자는 왜 하루 종일 걸어 다닐까?](chapters/ch13.md)
- [CH14. 상품을 어디에 배치해야 물류센터가 빨라질까?](chapters/ch14.md)
- [CH15. 주문 100개를 어떤 단위로 묶어 처리할까? ★](chapters/ch15.md)
- [CH16. 내일 물류센터에 몇 명의 작업자가 필요할까?](chapters/ch16.md)

**Season 4 — 물류센터를 늘리다 (P0에서 P1)**

- [CH17. 물류센터를 하나 더 짓기 전에 시뮬레이션해 보자 ★](chapters/ch17.md)
- [CH18. 서울 고객의 주문을 어느 물류센터에서 출고할까? ★](chapters/ch18.md)
- [CH19. 센터 세 곳에 재고를 어떻게 나눠 둘까?](chapters/ch19.md)

**Season 5 — 물류 데이터 플랫폼을 구축하다 (P1)**

- [CH20. 하나의 사건을 여러 시스템이 알아야 한다면](chapters/ch20.md)
- [CH21. 운영 DB의 데이터를 안전하게 가져오는 방법](chapters/ch21.md)
- [CH22. 분석 데이터를 레이크하우스로 옮겨야 할 때](chapters/ch22.md)
- [CH23. 지금 물류센터에서 무슨 일이 일어나고 있는가 ★](chapters/ch23.md)
- [CH24. 물류센터의 병목을 실시간으로 제어할 수 있을까? ★](chapters/ch24.md)
- [CH25. 물류 데이터가 틀리면 물류센터도 멈춘다](chapters/ch25.md)

**Season 6 — 데이터로 네트워크를 운영하다 (P2)**

- [CH26. 블랙프라이데이에도 물류센터는 멈추지 않아야 한다 ★](chapters/ch26.md)
- [CH27. 주문부터 배송 완료까지 추적하는 시스템](chapters/ch27.md)
- [CH28. 어제의 재고를 다시 계산할 수 있을까? ★](chapters/ch28.md)
- [CH29. 우리 회사는 주문 한 건당 얼마를 벌고 있을까? ★](chapters/ch29.md)
- [CH30. 데이터로 움직이는 물류회사의 완성 ★](chapters/ch30.md)

# 8. 저장소 및 구현 운영

## 8.1 저장소 구조 (목표)

```text
sangja-logistics/
├── README.md                        # 전체 연재 및 실행 안내 (한국어/영문 링크)
├── README.en.md
├── CLAUDE.md                        # AI 작업 지침 (헌법 경로, 역할 경계)
├── Makefile
├── configs/
│   ├── profiles/                    # P0/P1/P2 가상 workload
│   ├── layouts/                     # 물류센터 graph 및 용량
│   └── scenarios/                   # S00~S11 재현 설정
├── docs/
│   ├── plan/                        # constitution.md(이 문서) + chapters/chNN.md
│   ├── domain/
│   ├── architecture/
│   ├── adr/
│   ├── runbooks/
│   └── evidence/
├── blog/
│   ├── ch01/
│   │   ├── brief.md                 # 목표·학습 질문·범위
│   │   ├── notes.md                 # 학습 로그 (날것, 발행 안 함)
│   │   ├── references.md
│   │   ├── evidence.md
│   │   └── assets/
│   └── ...
├── applications/
│   ├── logistics-api/
│   │   ├── order/
│   │   ├── inventory/
│   │   ├── warehouse/
│   │   ├── execution/
│   │   ├── transport/
│   │   ├── returns/
│   │   └── db/migrations/
│   └── operations-console/
├── contracts/
│   ├── events/
│   └── api/
├── data-platform/
│   ├── connectors/
│   ├── streaming/
│   ├── lakehouse/
│   ├── transformations/
│   ├── orchestration/
│   └── data-quality/
├── simulator/
│   ├── world/
│   ├── workload/
│   ├── adapters/
│   └── scenarios/
├── intelligence/
│   ├── picking/
│   ├── slotting/
│   ├── batching/
│   ├── control/
│   ├── forecasting/
│   ├── allocation/
│   └── placement/
├── infrastructure/
│   ├── compose.yaml
│   └── version-lock.md
├── benchmarks/
│   ├── load/
│   ├── experiments/
│   └── results/
└── tests/
    ├── contract/
    ├── integration/
    └── e2e/
```

폴더는 필요할 때 만든다. 빈 미래 모듈을 대량 생성하지 않는다. 구조의 Kotlin package와 Python package 경계는 Chapter 03~04에서 확정한다. 발행 원고(draft)는 블로그 저장소 `jongwow-blog-v2`의 `content/series/sangja-logistics/NN-slug.md`에 `draft: true`로 직접 작성한다. 이 저장소의 `blog/chNN/`에는 brief·notes·references·evidence만 두고, 글은 tag와 commit SHA로 코드에 연결한다.

## 8.2 실행 프로필 및 명령 계약

아래는 구현할 예정인 명령이다. 실제 제공 여부는 해당 회차 tag의 README를 기준으로 한다.

```bash
# 최소 운영 환경 (CH03 이후)
make up PROFILE=core
make seed SCENARIO=S00
make test

# 시뮬레이션 (CH04 이후)
make simulate SCENARIO=S01 SEED=42 MODE=sim-fast

# 데이터 플랫폼 (해당 챕터부터 사용 가능)
make up PROFILE=data-batch
make up PROFILE=data-stream
make verify-data SCENARIO=S00

# 실험
make experiment ID=CH15-E01
make report ID=CH15-E01

# 통합 검증 및 정리
make smoke
make down
```

- `core`: PostgreSQL + API. simulator는 Python 환경으로 실행 가능.
- `events`: core + Kafka + CDC (CH20에는 polling publisher로 제한).
- `data-batch`: events + object storage/catalog/Trino + transformation/orchestration.
- `data-stream`: events + Flink/ClickHouse. batch 프로필 없이 독립 실행할 수 있게 한다.
- `full`: 필요한 경우에만 통합 실행. 개인 노트북에서 전체 스택 상시 실행을 요구하지 않는다.

Mac ARM64 및 Linux x86_64 이미지 지원을 확인한다. 지원하지 않는 기술의 이미지는 emulation 비용을 명시하거나 대체/축소 환경을 선택한다. 기본 smoke는 작은 메모리로 수행하도록 목표를 설정하고 실제 소비량을 측정한다. 클라우드 배포나 비용 발생 서비스는 필수가 아니다.

## 8.3 Git 및 버전 운영

- `main`: 누적적으로 동작하는 프로젝트. 기능 브랜치 예: `chapter/06-inventory-reservation`.
- `chapter-01`~`chapter-30`: 해당 글에서 설명한 구현과 증거의 immutable tag. tag를 다른 commit으로 강제 이동하지 않는다. 수정 필요 시 `chapter-06-r1` 등 별도 tag와 정정 기록.
- 모든 글은 commit SHA와 실행 명령을 명시한다. tag가 존재하지 않으면 존재한다고 쓰지 않는다.
- DB migration은 이미 발행한 migration을 수정하지 않고 새 migration을 작성한다. local reset은 명시적인 파괴적 명령으로 분리한다.
- event schema 변경은 compatible evolution을 우선하고 breaking change의 consumer migration을 기록한다.
- 버전 잠금: JVM, Python, build dependencies, containers, connector versions, schema/catalog version. 보안 업데이트와 과거 tag 재현 환경의 차이를 문서화한다.
- 실제 기업 데이터, 회사 내부 코드, 업무상 비공개 지식, API credentials는 사용하거나 커밋하지 않는다.

## 8.4 테스트 피라미드와 회귀 검증

| 종류 | 대상 | 발행 gate |
|---|---|---|
| Unit | 상태 머신, 계산, graph, 정책 | 빠르게 반복, 핵심 규칙 검증 |
| Property/invariant | 재고 보존, 상태 전이, 수량 non-negative | 관련 불변 조건에 랜덤/경계 사례 |
| Integration | 실제 PostgreSQL transaction, Kafka, CDC, sinks | mock만으로 정합성을 주장하지 않음 |
| Contract | 이벤트 schema, adapter API, tenant scope | producer/consumer compatible |
| End-to-end | S00 주문, 출고, 반품, 분석 | 시즌 종료 및 주요 변경마다 실행 |
| Fault injection | timeout, duplicate, restart, stale state | 관련 회차의 실패·복구 증거 |
| Benchmark | throughput, latency, sim outcome | 환경 및 seed 명시, 원자료 저장 |

CI는 최소 프로필을 기본으로 한다. 큰 데이터 플랫폼과 장시간 실험은 별도 job으로 분리할 수 있다. 테스트 실패 시 삭제·skip으로 통과시키지 않는다. known failure는 사유 및 추적 항목을 남긴다.

## 8.5 ADR 템플릿

```markdown
# ADR-NNN: 결정 제목
- Status: Proposed | Accepted | Superseded
- Chapter:
- Date:
- Context: 어떤 문제인가?
- Constraints: 데이터·물리·비용·운영 조건
- Options: 최소 두 가지 현실적 대안
- Decision: 선택한 방식과 이유
- Consequences: 얻는 것과 포기하는 것
- Evidence: 테스트/벤치마크/공식 문서 링크
- Revisit when: 변경을 고려할 조건
- Supersedes: 이전 ADR (있다면)
```

# 9. 기술 블로그 집필 가이드

## 9.1 한 편의 기본 구조

1. **Hook:** 구체적인 물류 문제 또는 실패 상황으로 시작한다. 기술 이름으로 시작하지 않는다.
2. **Context:** 이전 회차에서 구축한 상태와 이번에 달라진 회사 상황을 간단히 연결한다.
3. **Domain:** 필요한 용어를 실물 작업과 연결한다. 비즈니스 목표와 엔티티를 설명한다.
4. **Requirements:** correctness, latency, throughput, cost, SLA, constraints 중 이번 글의 우선순위.
5. **Design alternatives:** 적어도 두 가지 실제로 가능한 접근. 단순한 baseline을 공정하게 다룬다.
6. **Decision & architecture:** 선택한 설계와 이유, 데이터 모델 및 시스템 경계.
7. **Implementation:** 핵심 코드와 흐름. 전문은 repository tag로 연결한다.
8. **Verification & result:** 방법, 환경, 결과, guardrails, 실패/반례. 실험 전 수치 예측은 가설로 표시한다.
9. **Trade-offs & limitations:** 현재 선택이 실패하는 조건, 생략한 것, production으로 가기 위한 작업.
10. **Next:** 다음 편에서 해결할 하나의 문제, 코드/참고 자료 링크.

비중의 기본값은 도메인/문제 20%, 설계 35%, 구현 20%, 검증 20%, 한계 5%다. 실제 회차 특성에 맞게 조정한다.

**일반 글과 대표(★) 글 (ADR-0003).** 위 10단계는 대표 글의 전체 구조다. 일반 글은 아래 6단계로 짧게 쓴다. 각 단계에 위 10단계가 대응한다.

1. 장면 (Hook): 숫자나 실패 한 장면으로 시작한다.
2. 이번 질문 (Context, Domain, Requirements): 핵심 질문 한 줄과 이전 편과의 연결. 용어는 필요한 만큼만 푼다.
3. 선택지 (Design alternatives): 2~3개. 단순한 baseline을 공정하게 다룬다.
4. 내가 고른 것 (Decision): 이유와 포기한 것.
5. 해 보니 (Implementation, Verification): 증거 한두 개와 틀렸던 것 하나.
6. 한계와 다음 (Trade-offs, Next): 실패하는 조건, 다음 질문, tag와 실행 명령.

대표 글은 여기에 핵심 코드 발췌, 증거 표(방법·환경·결과·반례), ADR 요약, 재현 절차를 더한다. 일반 글이라도 tag, 재현 명령, 가정과 한계, 다음 글 연결(§1.6 출판 기준)은 짧게라도 남긴다.

## 9.2 회차 초안 템플릿

```markdown
---
title: ""
translationKey: "series/sangja-logistics/NN-slug"
draft: true
tags:
  - logistics
description: ""
date: YYYY-MM-DD
code_ref: null # chapter-NN tag + commit SHA
scenario_refs: []
experiment_refs: []
---

# [문제 중심 제목]

> 이번 글에서 풀 문제를 한 문장으로 정의한다.

## 이전 이야기와 이번 문제
## 물류 도메인과 요구사항
## 가능한 설계 대안
## 우리가 선택한 설계
### 데이터 모델
### 시스템 흐름
### 실패 시 어떻게 되는가
## 핵심 구현
## 검증 및 실험 결과
## 처음 가설과 틀렸던 것
## 한계와 Trade-off
## 다음 이야기
## 직접 실행해 보기
## 참고 자료
```

## 9.3 문체와 설명의 밀도

- 1인칭 또는 일관된 '우리의 가상 물류회사' 관점. 읽기 편한 한국어로 작성한다.
- 기술 이름은 필요한 경우 처음에 한국어 설명과 함께 영어를 표기한다.
- 긴 추상적인 서론보다 구체적 사례와 데이터로 시작한다. 예: 재고 1개에 주문 두 개가 동시에 들어온다.
- 코드 블록에는 독자가 이해할 수 있는 핵심 부분만 제시한다. pseudocode와 실제 실행 코드의 차이를 표시한다.
- 과장 표현과 빈 수식어를 제거한다. “혁신적”, “압도적”, “실무 수준 완벽 구현”보다 측정된 결과와 한계가 중요하다.
- 기술 비교는 표로, 처리 흐름은 sequence diagram으로, 상태 전이는 state diagram으로 표현한다.
- 용어 일관성: order/line/task/parcel/shipment을 혼용하지 않는다. 재고 정확성, 이벤트 전달 보장, exactly-once의 scope를 명확히 한다.
- 현직 대기업 개발자를 독자로 상정하되 실제로 그들이 어떻게 반응할지 보장하지 않는다. 읽는 사람이 trade-off에 이견을 제시할 여지를 남긴다.
- AI 문체(번역투, 기계적 병렬, "A가 아니라 B" 대구 반복, 같은 종결어미 연속, 특수문자 남용)를 줄인다. 절차는 §9.6이다.
- 본문 수치는 이해하기 쉬운 단위로 반올림한다(예: 1,245원은 "1,200원 남짓", 861.7만원은 "900만원 가까이"). 정확한 값은 저장소(설정, evidence)에 두고 본문에서 링크한다. 반올림한 값끼리 더하고 뺀 결과가 맞도록 표의 단위를 고른다.
- 작업 과정이나 산출물 목록을 길게 설명하지 않는다. 독자가 읽을 이유가 없는 메타 설명("이번 회차는 무엇을 만들었다")은 저장소 README와 evidence로 보낸다.
- AI 사용 표기는 글 머리 한 줄로 한다: "이 글은 AI의 도움을 적극적으로 받아 작성되었습니다 :)" (저자 결정 2026-12-06). "AI의 도움"은 블로그의 `series/sangja-logistics/ai-usage` 페이지로 링크한다. 그 페이지는 AI를 어디에 쓰는지와 지키는 원칙만 짧게 적고, AI와 저자의 역할을 나눠 적지 않는다.

## 9.6 문체 윤문 파이프라인

AI가 쓴 원고가 AI처럼 읽히지 않게 하는 절차다. 도구는 [im-not-ai](https://github.com/epoko77-ai/im-not-ai)의 `humanize-korean` 스킬(MIT, Claude Code 플러그인)이다. 이 스킬은 내용은 그대로 두고 문체·리듬·표현만 고친다.

**적용 범위.** AI가 쓴 문장에만 고쳐 쓰기를 적용한다. 저자가 쓴 문장에는 진단(`/humanize-scan`)만 돌리고, 고칠지는 저자가 정한다(§10.5). `AI 초안 — 저자 검토 전` 블록도 AI 문장이므로 대상이다. 다만 윤문해도 표시는 그대로 두고, 저자 검토 뒤에만 지운다.

**순서.** 원고 작성(③ write)이 끝난 뒤, §10.4 검수 전에 돈다.

1. 원본을 보존한다: `cp <원고> blog/chNN/humanize/before.md`
2. 진단: `/humanize-scan`에 원고 본문을 넣는다. "손볼 게 적습니다"면 4번으로 간다.
3. 윤문: `/humanize-korean`을 장르 `blog`, 강도 보수(light 또는 standard 경로)로 돌린다. 작업 폴더는 `blog/chNN/humanize/`다(`_workspace/`는 커밋하지 않는다). 결과를 원고에 반영한다.
4. 가드: `uv run tools/blog/prose_guard.py blog/chNN/humanize/before.md <원고>`. exit 0이어야 한다. 실패하면 바뀐 보호 항목(숫자, 표, 코드, 링크, 제목, 표시)을 원본대로 되돌리고 다시 돌린다.
5. 블로그 저장소의 `content.test.ts`를 돌린다.
6. 기록: `blog/chNN/humanize/report.md`에 진단 판정, 경로, 변경률, 가드 결과를 남긴다. `before.md`는 커밋하지 않는다(원고의 git 이력으로 충분하다).

**가드가 막는 것.** frontmatter, HTML 주석, 코드 블록(mermaid 포함), 표, 제목, 인라인 코드, 링크, 숫자, `[Rnn]` 출처 표시, KaTeX `\$`, `AI 초안 — 저자 검토 전`·`[저자가 쓸 곳]` 표시다. 이 중 하나라도 바뀌면 문체 수정이 아니라 내용 수정이므로 실패로 본다.

**하지 않는 것.** 윤문으로 내용을 더하거나 빼지 않는다. 윤문 결과를 "사람이 썼다"는 근거로 쓰지 않는다. 글 머리의 AI 사용 표기는 윤문 여부와 관계없이 유지한다.

## 9.4 시각 자료 기준

각 글은 설명에 실질적으로 기여하는 1~3개의 도표를 우선한다. 꼭 필요한 경우만 더 사용한다.

| 내용 | 권장 그림 |
|---|---|
| 시스템 경계 | C4 context/container 또는 간단한 flowchart |
| 트랜잭션/이벤트 순서 | sequence diagram, timeline |
| 도메인 모델 | ERD, state diagram |
| 물리적 최적화 | 창고 평면도, 이동 경로, heatmap |
| 결과 비교 | 동일 축의 그래프, 분포 및 guardrail |
| 운영 | 실제 실행한 dashboard screenshot 또는 명시된 mockup |

도표의 화살표 의미, 데이터 방향, 정본 경계를 설명한다. AI로 생성한 컨셉 이미지를 실물 창고 사진이나 실행 결과처럼 사용하지 않는다. 그래프의 수치는 결과 파일로부터 생성하고 예시 그래프는 `Illustrative / 예시` 표시를 넣는다. 그림은 코드/데이터에서 재생성 가능한 SVG/PNG를 우선한다.

## 9.5 대표 글 전략

CH05, CH06, CH10, CH23, CH28, CH15, CH24, CH18, CH26, CH29, CH17, CH30은 특히 검증과 설계 대안에 투자할 후보(★)다. 그중 CH05, CH28, CH24, CH18, CH17, CH29를 포트폴리오 대표 묶음으로 고려한다. 모든 글이 같은 깊이를 가져야 하는 것은 아니다.

영문 README에 Problem → Design → Evidence → Limitations → Link 구조로 대표 글의 요약을 제공한다. 영어 번역은 한국어 연재 진행을 늦추지 않도록 대표 글부터 선택적으로 수행한다.

# 10. AI 협업 프로토콜

이 문서는 사람뿐 아니라 AI coding/writing agent의 지속적인 작업 지침으로 사용한다. AI가 전체 시스템을 한 번에 작성하거나 테스트 결과를 추정하여 발행하는 것은 금지한다. 회차 단위로 진행하고 모든 변경은 실제 저장소 상태와 대조한다.

## 10.1 회차 착수 절차

1. 헌법(`docs/plan/constitution.md`)의 공통 설계 기준과 해당 `chapters/chNN.md`, Jira의 선행 회차 상태를 읽는다.
2. 저장소의 실제 코드·README·migration·ADR·이벤트 계약·최근 commit을 확인한다. 문서만 읽고 구현이 존재한다고 추정하지 않는다.
3. `blog/chNN/brief.md`를 생성 또는 업데이트한다: 목표, 핵심 질문, **이번에 모르는 것 3가지**, 현재 상태, 구현 범위, 비목표, 테스트 계획, 증거 요구사항, 예상 그림.
4. 공식 문서와 공개 기술 자료를 조사한다. 실제 링크·제목·발행일·확인 날짜·주장 범위를 기록한다.
5. 계획과 현재 상태 사이의 차이를 먼저 기록하고, 기존 확정 계약을 바꾸는 경우 ADR과 migration 계획을 작성한다.
6. 최소 기능을 구현한 뒤 회차와 관련된 테스트 및 기존 회귀 테스트를 실행한다.
7. 실험을 수행하고 원자료·환경·command·commit을 증거 파일에 기록한다.
8. 검증된 코드와 증거를 바탕으로 글을 작성한다. 미실행 결과는 미실행으로 표기한다.
9. 독립 리뷰 관점에서 정합성, 기술 정확성, 재현성, 표현, 이전/다음 회차 일관성을 검토한다.
10. 발행 준비 상태를 업데이트한다. 실제 발행과 git tag/push는 사용자가 요청하거나 승인한 범위 안에서 진행한다.

## 10.2 역할 분리

| 역할 | 책임 | 금지 사항 |
|---|---|---|
| Planner / Researcher | 문제 정의, 범위, 출처, 대안, 테스트 계획 | 존재하지 않는 구현을 전제 |
| Implementer | 코드, migration, contract, 테스트 | 테스트 삭제·실패 은폐, 무단 범위 확대 |
| Experimenter | scenario, baseline, seed, 실행 결과 | 유리한 결과만 선택, 수치 발명 |
| Writer | 이해 가능한 기술 글, 도표, 명확한 한계 | 가상 수치를 실측으로 표현, 출처 오용 |
| Reviewer | 독립 검토, 반례, 데이터 정합성, 실행 가능성 | 근거 없는 승인, 실제 미실행을 통과 처리 |

역할을 별도 agent로 나누거나 하나의 agent가 순서대로 수행할 수 있다. 가능하면 reviewer는 구현자 설명을 그대로 받아들이기보다 실제 diff, test output, evidence를 확인한다.

## 10.3 재사용 프롬프트: 회차 실행

아래 블록을 작업 agent에게 전달하고 `CHNN`만 변경한다.

```text
프로젝트의 LOGISTICS_ENGINEERING_MASTER.md를 기준으로 CHNN을 진행하라.

1. 해당 회차와 공통 도메인/계약/실험 규칙을 읽어라.
2. 실제 저장소와 선행 회차의 결과를 조사하여 현재 상태를 확인하라.
3. 문제 정의, 설계 대안, 범위, 테스트/실험 계획을 brief.md에 작성하라.
4. 최소한의 필요한 기능을 구현하라. 기존 계약을 변경하면 이유와 migration을 기록하라.
5. 실제 테스트와 실험을 실행하고 원자료, 실행 명령, 버전, commit, 실패 여부를 evidence.md에 기록하라.
6. 결과를 기반으로 한국어 기술 블로그 draft.md를 작성하라.
7. 공식 자료의 출처, 날짜, 근거 범위를 references.md에 기록하라.
8. 설계 및 코드 리뷰, 재현성 검수, 글의 사실 검증을 수행하라.
9. 마지막에 수행한 작업, 변경 파일, 테스트 결과, 미해결 문제, 다음 회차에 필요한 계약을 보고하라.

지침:
- 구현하지 않은 기능, 실행하지 않은 테스트, 측정하지 않은 숫자를 사실처럼 작성하지 마라.
- 기술 스택보다 물류 문제와 데이터 정합성을 우선하라.
- 사용자가 요청하지 않은 발행, 원격 push, 외부 서비스 비용 지출을 하지 마라.
- 한 회차를 넘는 대규모 확장이 필요하면 spike 또는 backlog로 분리하라.
- 현재 회차에 필요한 수준을 넘는 production 기능을 무리하게 구축하지 마라.
- 완료 기준을 충족하지 못하면 blocked/partial로 보고하고 publish-ready로 표시하지 마라.
```

## 10.4 재사용 프롬프트: 글 검수

```text
CHNN 초안을 senior data engineer 및 fulfillment system engineer 관점으로 검토하라.

- 물류 도메인 용어와 실제 상태 전이가 올바른가?
- transaction/ordering/dedup/replay의 보장 범위를 잘못 설명하지 않았는가?
- 데이터 모델의 grain, 키, time semantics, 정본이 일관적인가?
- 선택한 기술의 이유와 현실적인 대안이 제시되었는가?
- baseline과 실험 통제 변수가 공정한가? metric과 분모가 정확한가?
- 예시/시뮬레이션/실측/공개 사례가 명확히 구분되는가?
- 코드와 글이 같은 commit 기준인가? 재현 명령이 실제로 존재하는가?
- 이전 회차 계약과 충돌하지 않는가? 다음 편의 문제로 자연스럽게 연결되는가?
- 공개 자료의 주장 범위를 넘어 실제 회사의 내부 구현을 추측하지 않았는가?

각 발견 사항을 Critical / Major / Minor로 분류하고 근거와 수정 방법을 제시하라.
실제 실행 확인이 불가능하면 확인하지 못한 범위를 밝혀라.
Critical/Major를 해결하기 전에는 발행 가능으로 판정하지 마라.
```

## 10.5 학습 운영과 사람/AI 경계

이 연재는 저자가 직접 실행하며 배우는 과정이다. AI가 핵심 구현을 대신하면 글의 판단 근거가 저자의 것이 아니게 된다.

| 사람이 직접 | AI에 위임 가능 |
|---|---|
| 도메인 모델, 불변 조건, 핵심 트랜잭션·동시성 로직 | 스캐폴딩, 인프라·빌드 설정, 보일러플레이트 |
| 실험 설계 (baseline, metric, 가설) | 테스트 케이스 확장, 반례 탐색 |
| 글의 판단 문장과 결론 | 출처 조사, 검수(10.4), 도표 초안 |

- ★ 대표 글의 핵심 코드는 저자가 직접 작성한다. AI는 리뷰어로만 참여한다.
- `blog/chNN/notes.md`는 학습 로그다. 몰랐던 것, 틀린 가정, 막힌 지점, 읽은 자료를 날것으로 남긴다. 정리하지 않는다.
- 회차 완료 시 brief의 "모르는 것 3가지"에 답하고, 처음 가설과 달랐던 점을 글의 `처음 가설과 틀렸던 것` 섹션 원재료로 쓴다.
- 진행 중 발견한 질문·버그·아이디어는 즉시 Jira로 캡처한다. md에 TODO를 쓰지 않는다.

# 11. 리뷰·출판·진행 관리

## 11.1 회차 상태 모델

`PLANNED → RESEARCHED → DESIGNED → IMPLEMENTED → VERIFIED → DRAFTED → REVIEWED → PUBLISHED`

- `BLOCKED`는 어느 상태에서든 병행 표시 가능하다. blocker와 해결 조건을 기록한다.
- 문서 중심 회차는 implementation을 문서·fixture 산출물로 정의한다. 억지로 제품 코드를 추가하지 않는다.
- `VERIFIED`는 회차 완료 기준에 해당하는 실제 검증이 수행된 경우에만 사용한다.
- `PUBLISHED`는 실제 발행 URL 및 tag가 확인된 경우에만 사용한다.
- 회차 수정 시 다시 필요한 단계로 돌아간다. 발행 이후 수정본에는 변경 이력을 유지한다.

## 11.2 발행 전 Definition of Done

- [ ] 핵심 질문과 물류 비즈니스의 이유가 명확하다.
- [ ] 이전 회차 상태와 선행 의존성이 실제로 존재한다.
- [ ] 해당 회차의 scope 및 non-goals를 명시했다.
- [ ] 현실적인 대안과 선택 이유, 비용/한계를 다뤘다.
- [ ] 엔티티 grain, 상태, 정본, 이벤트 시각의 의미가 일관된다.
- [ ] 구현 및 회귀 테스트의 결과와 실행 방법을 기록했다.
- [ ] 실험을 포함하는 경우 baseline, metric, seed, 환경, 원자료를 제공한다.
- [ ] 가상 숫자, 추정, 시뮬레이션, 실측 및 공개 사례를 구분한다.
- [ ] 실제 기업 내부 설계라고 추정하거나 과장하지 않는다.
- [ ] 공식 출처의 링크와 주장 범위를 확인했다.
- [ ] 도표의 데이터·레이블·화살표가 본문과 일치한다.
- [ ] 코드와 글이 동일 commit 기준이며 독자 실행 명령이 유효하다.
- [ ] secret, 실제 개인 정보, 비공개 업무 데이터가 없다.
- [ ] 문체 윤문 파이프라인(§9.6)을 돌렸고 `prose_guard.py`가 exit 0이다.
- [ ] 검수의 Critical/Major 이슈를 해결했다.
- [ ] 다음 회차와의 연결 및 현재 한계를 명시했다.
- [ ] 발행 이후 tag와 URL을 진행표에 기록했다.

## 11.3 품질 평가표

점수는 리뷰 보조 지표일 뿐 발행 gate를 대체하지 않는다. 특히 correctness와 evidence의 치명적 오류는 총점과 관계없이 차단한다.

| 영역 | 배점 | 기대 기준 |
|---|---:|---|
| Domain correctness | 20 | 물리적/논리적 상태, 업무 규칙, 실패 처리 |
| System design | 20 | 정본, 데이터 흐름, trade-off, 적정 복잡도 |
| Data engineering | 15 | 모델, grain, 이벤트, 품질, 시각·이력 |
| Evidence & reproducibility | 25 | 실제 검증, 반례, 공정한 실험, 재현 |
| Writing & visualization | 15 | 읽기 흐름, 정확한 예제, 유용한 도표 |
| Series continuity | 5 | 누적 시스템, 선행/다음 회차 |

권장 발행 수준은 대표(★) 글 85/100 이상, 일반 글 80/100 이상이며 둘 다 Critical/Major 0건이다. 일반 글은 아래 배점을 쓴다 (ADR-0003).

| 영역 | 대표 글 | 일반 글 |
|---|---:|---:|
| Domain correctness | 20 | 20 |
| System design | 20 | 20 |
| Data engineering | 15 | 15 |
| Evidence & reproducibility | 25 | 15 |
| Writing & visualization | 15 | 25 |
| Series continuity | 5 | 5 |

일반 글에서 증거 비중을 낮춰도 correctness와 evidence의 치명적 오류 차단은 그대로다. 점수는 reviewer가 근거와 함께 매긴다. 자기 평가를 객관적인 업계 검증으로 표현하지 않는다.

## 11.4 진행 현황

진행 상태의 Source of Truth는 Jira다. 이 문서에 사본 표를 두지 않는다 (드리프트 방지).

```text
project = DEV AND labels = "proj:sangja-logistics" ORDER BY created ASC
```

- 시즌 = Epic (끝이 있음), 회차 = Story. 다음 시즌 티켓은 직전 시즌 gate 통과 시 생성한다.
- Jira 상태 ↔ 11.1 상태: `To Do`=PLANNED, `In Progress`=RESEARCHED~DRAFTED(티켓 체크리스트로 추적), `In Review`=초안 완료·저자 리뷰 대기, `Done`=PUBLISHED(URL·tag 확인 후).
- 동시 `In Progress`는 최대 2건. 권장 패턴: CH(n) 집필 + CH(n+1) 구현.
- 발행 URL과 tag는 해당 Story 코멘트에 기록한다.

## 11.5 지속 가능한 집필 리듬

발행 날짜는 현재 고정하지 않는다. 단일 회차 또는 회차 묶음마다 research/design → build/verify → write/review 순서를 따른다. 한 번에 진행 중인 글은 1~2개로 제한하고, 첫 시즌 완료 후 다음 시즌의 실제 작업량을 다시 평가한다. 30편 전체를 선개발한 뒤 발행하지 않는다.

개인 프로젝트의 주요 위험은 완성도 부족보다 과도한 범위와 중단이다. 이 프로젝트에서 완주는 품질·범위보다 우선한다(ADR-0003). 매 시즌이 독립적으로 실행 가능한 checkpoint가 되게 한다. 특히 CH11 완료만으로도 운영 시스템 프로젝트, CH16 완료만으로도 "운영 시스템과 데이터로 흑자를 만든 회사" 프로젝트, CH25 완료만으로도 end-to-end 데이터 플랫폼 프로젝트로 공개할 수 있어야 한다.

# 12. 레퍼런스와 사실 검증

## 12.1 공개 물류·엔지니어링 사례 (초기 조사)

다음 자료는 2026-11-30 기준 검색 결과에서 공개 제목과 URL을 확인한 초기 참고 목록이다. 개별 회차에서 원문 전체를 다시 읽고 근거 범위와 원문 게시일을 확인해야 한다. 아래 목록 자체가 해당 기업의 내부 설계나 수치에 대한 검증을 대체하지 않는다.

| 자료 | 관련 회차 | 활용 범위 |
|---|---|---|
| [쿠팡을 움직이는 WMS 물류 기술의 비밀](https://news.coupang.com/archives/18754/) | 01~03, 18 | WMS, 물류 흐름, 배송지와 재고 기반 센터 선택 공개 사례 |
| [The evolution of Amazon’s inventory planning system](https://www.amazon.science/latest-news/the-evolution-of-amazons-inventory-planning-system) | 16, 18~19 | 재고 배치, 주문 할당, 공급망 계획의 문제 정의 |
| [How Amazon reworked its fulfillment network to meet customer demand](https://www.amazon.science/news-and-features/how-amazon-reworked-its-fulfillment-network-to-meet-customer-demand) | 17~19 | 물류 네트워크 지역화 및 서비스·비용 고려 |
| [We replaced Redis with MySQL for inventory reservations—and it scaled](https://shopify.engineering/scaling-inventory-reservations) | 05~06, 26 | 예약 정합성, 관계형 DB 선택, shadow migration 비교 |
| [How Amazon robots navigate congestion](https://www.amazon.science/latest-news/how-amazon-robots-navigate-congestion) | 13, 15, 24 | 물리적 혼잡과 작업 할당; 인간 피킹 모델에 그대로 적용하지 않음 |
| [How events like Prime Day helped Amazon navigate the pandemic](https://www.amazon.science/latest-news/how-peak-events-like-prime-day-helped-amazon-navigate-the-pandemic) | 16~17, 26 | 피크 계획과 capacity/시뮬레이션 문제 |

## 12.2 기술 문서 탐색 시작점

아래는 회차별 공식 문서를 찾아갈 때 사용할 시작점이다. 특정 버전의 지원 기능과 API를 구현 전 확인하고, 사용한 세부 문서 링크를 references.md에 추가한다.

| 기술 | 공식 문서 시작점 | 확인할 항목 |
|---|---|---|
| PostgreSQL | https://www.postgresql.org/docs/ | MVCC, isolation, row locks, SKIP LOCKED, logical decoding |
| Spring Boot | https://docs.spring.io/spring-boot/ | transaction, integration test, configuration |
| Kafka | https://kafka.apache.org/documentation/ | key, ordering, consumer groups, transaction, retention |
| Debezium | https://debezium.io/documentation/ | PostgreSQL snapshot, replication slot, outbox event router |
| Iceberg | https://iceberg.apache.org/docs/ | catalog, snapshot, schema/partition evolution, maintenance |
| Trino | https://trino.io/docs/current/ | Iceberg connector, catalog, query semantics |
| dbt | https://docs.getdbt.com/ | models, incremental, tests, snapshots |
| Airflow | https://airflow.apache.org/docs/ | scheduling, data interval, retry, backfill |
| Flink | https://flink.apache.org/ | event time, watermark, state, checkpoint, sink guarantees |
| ClickHouse | https://clickhouse.com/docs/ | MergeTree, insert deduplication, eventual merge, query correctness |
| SimPy | https://simpy.readthedocs.io/ | virtual time, event, resource, process |
| OR-Tools | https://developers.google.com/optimization | routing, CP-SAT, solver status, time limits |
| LightGBM | https://lightgbm.readthedocs.io/ | regression/quantile, parameters, reproducibility |
| OpenTelemetry | https://opentelemetry.io/docs/ | trace propagation, metrics, sampling |

추가 조사 주제: warehouse order picking review, slotting and order batching literature, queueing theory, activity-based costing, multi-echelon inventory, discrete-event simulation validation. 학술 자료는 원문·DOI·연도·실험 환경·제약을 확인하고 숫자를 원문 조건과 함께 제시한다. 논문에 접근할 수 없으면 초록의 범위를 넘는 결론을 쓰지 않는다.

## 12.3 주장별 검증 레코드

```markdown
| Claim ID | 주장 | 분류 | 근거 링크/경로 | 확인일 | 제한 |
|---|---|---|---|---|---|
| CH06-C01 | 조건부 update가 oversell을 방지했다 | MEASURED_LOCAL | test report + commit | YYYY-MM-DD | 단일 PostgreSQL 환경 |
| CH15-C01 | batch policy가 거리/라인을 줄였다 | SIMULATED | experiment manifest + raw results | YYYY-MM-DD | synthetic workload |
| CH18-C01 | 가상 센터의 배송비 가정 | ASSUMPTION | scenario config | YYYY-MM-DD | 실제 운송료 아님 |
```

위 두 결과 주장은 기록 양식의 예시이며 실제 측정 결과가 아니다. 첫 발행 전 검증 상태를 확인하고 미실행 주장은 `NOT_RUN`으로 변경하거나 삭제한다.

분류: `PUBLIC_SOURCE`, `ASSUMPTION`, `ESTIMATE`, `SIMULATED`, `MEASURED_LOCAL`, `NOT_RUN`. 원자료에서 도출한 수치는 계산식과 단위를 기록한다. 공식 문서의 보장 범위와 실제 시스템의 end-to-end 보장을 혼동하지 않는다. 공개 글의 URL, 제목, 원문 게시일, 접근일을 검증하고 인용은 필요한 최소 범위에서 한다. 실제 회사 내부 구조라고 주장하는 대신 '공개 자료에서 확인한 문제를 바탕으로 우리가 선택한 설계'라고 표현한다.

# 13. 범위 관리와 변경 이력

## 13.1 범위 조정 원칙

- 첫 번째 완결 목표: CH01~11. 최소한의 운영 API, PostgreSQL, simulator만으로 완성한다. CH20 이후 인프라(Kafka, CDC, lakehouse, streaming)를 미리 도입하지 않는다.
- 두 번째 목표(1차 완주): CH12~16. 운영 DB 복제본 위 측정 계층으로 KPI를 재고, 시뮬레이터에서 노동비 최적화를 검증한다. 데이터 플랫폼(CH20~25)은 다중 센터와 소비자 증가가 요구할 때 도입한다 (ADR-0005).
- 어려운 기술은 spike로 제한한다. 예: Iceberg sink 호환성을 검증하지 못하면 batch writer를 채택하고 해당 제약을 설명한다.
- 단순화가 필요한 순서: 화려한 UI → 복잡한 배포 → 고급 ML → exact optimizer → 추가 비즈니스 예외. 핵심 재고 불변 조건·테넌트 격리·이벤트 계약·실험 정직성은 제거하지 않는다.
- 회차가 과도하게 커지면 핵심 질문을 유지한 채 부록 또는 후속 글로 분리한다. 30편은 목표 구성이지 변경 불가능한 계약이 아니다. 번호·제목 변경 시 기존 발행 링크를 보존한다.

## 13.2 주요 리스크와 대응

| 리스크 | 대응 / 트리거 |
|---|---|
| 물류 도메인 경험 부족 | 공개 자료, 전문가 리뷰 기회, 상태 머신/불변 조건 검증. 실물 검증 부재 공개 |
| 과도한 기술 스택 | 회차별 도입, profile 분리, 대안 허용. 명확한 필요가 없으면 생략 |
| 개인 컴퓨터 자원 부족 | 작은 smoke, 독립 모드, workload replay, ARM 호환 검사 |
| simulator와 실제 현장 차이 | 가정·제약 공개, paired seeds와 민감도 분석, 결과 외삽 금지 |
| AI가 만든 잘못된 코드/수치 | 실제 테스트·리뷰·근거 파일, 실패 공개, human approval |
| 연재가 개발 속도를 따라가지 못함 | WIP 제한, 시즌별 발행 gate, 대표 글 중심 품질 투자 |
| 앞 회차와 데이터 모델 불일치 | ADR, migration, compatibility test, immutable tags |
| 고급 기술에 대한 과장 | 공식 문서 검증, 전달/처리/업무 효과 보장 구분, 근거 수준 표시 |
| 기업 기밀/개인정보 노출 | 합성 데이터와 공개 자료만 사용, secret scan |

## 13.3 최초 실행 체크리스트

- [x] 새 저장소를 준비하고 이 파일을 `docs/plan/`에 둔다.
- [ ] README에 프로젝트 한 문장, 현재 상태, 라이선스 선택 필요 여부를 적는다.
- [ ] CH01 brief를 작성하고 사업 가정/KPI/규모 계산을 검토한다.
- [ ] CH01에서 코드 구현은 요구하지 않는다. 최소 문서·config 산출물로 시작한다.
- [ ] CH02~04에서 공통 도메인과 simulator를 확정한다.
- [ ] CH05~06에서 재고 불변 조건과 동시성 테스트에 집중한다.
- [ ] CH11에서 첫 번째 통합 데모를 완성하고 다음 시즌 진입 여부를 검토한다.

## 13.4 변경 이력 양식

| 버전 | 날짜 | 변경 내용 | 이유 / 영향 |
|---|---|---|---|
| 1.0 | 2026-11-30 | 초기 연재 마스터 플랜 | 6개 시즌 30편, 공통 설계 및 검증 기준, 집필/AI 운영 |
| 1.1 | 2026-11-30 | 헌법/회차 명세 분리, 진행표→Jira, 원고 위치→블로그 저장소, 10.5 학습 운영 추가 | AI 컨텍스트 비용 절감, 사본 드리프트 제거, 학습 목표 보호 |
| 1.2 | 2026-11-30 | §2.7 출고 약속을 수락 시점에 확정, Promise deferral rate 추가 (ADR-0001). §2.2 주문당 이벤트 목표를 잠정으로 표시 | 사후 판정으로 SLA 분모를 조작할 수 있는 경로 제거. 이벤트 30/33은 근거가 없어 CH02 이벤트 카탈로그에서 확정 (CH01 Codex 검토) |
| 1.3 | 2026-12-02 | §2.7 KPI 정의 보완 (ADR-0002): Promise deferral 분자를 15:00 이전 수락으로 한정, 비영업일 분모 포함·사유 추가, 재고 부족을 고객사 미입고/Sangja 재고 오차로 분리. On-time 취소 전부 제외·주문 단위(마지막 parcel)·KST 날짜 귀속. Inventory accuracy 버킷 = SKU × location | 분자·분모 대상 불일치와 재고 부족 귀책 왜곡 제거, 집계 grain 확정. 약속 시각 이후 취소 제외는 한계로 명시 (CH01 §10.4 검수, 저자 결정) |
| 1.4 | 2026-12-05 | 로드맵 재정리 (ADR-0003): 목표 우선순위(완주 > 독자 > 학습·포트폴리오), 1차 완주 = 시즌 3 gate, CH14를 CH15에 합침(번호 유지, 29편), 일반 글/대표 글 구조(§9.1)와 평가 배점(§11.3), 글 한 편 세션 상한 3회 | CH01이 1주 넘게 걸려 완주 위험이 커짐. 시즌 4~6 목차는 시즌 3 이후 확정. 제안서: `docs/plan/roadmap-v2-proposal.md` |
| 1.5 | 2026-12-05 | 성장 서사 (ADR-0004): 회차 번호·선행·순서는 유지하고, 시즌을 성장 단계(P0~P2)에 연결, 회차마다 회사 상황·터진 문제·푸는 기술을 `growth-narrative.md`에 정리 | 저자가 "기술 중심은 유지하되 회사가 성장하는 순서로 구축하고 문제를 푸는 연재"를 원함. 기술 주제 나열처럼 읽히는 문제 해소 |
| 1.6 | 2026-12-05 | 회차 재배열 (ADR-0005, ADR-0004 대체): 기술 계층 순서에서 회사 성장 순서로. 시즌 3 = 데이터로 흑자(구 15·19·20·21·23 → 12~16), 시즌 4 = 센터 늘리기(구 29·24·25 → 17~19), 시즌 5 = 데이터 플랫폼(구 12·13·14·16·22·18 → 20~25), 시즌 6 = 구 26·27·17·28·30 → 26~30. 1차 완주 = CH16, CH14 합침 철회(30편). §1.6, §4.2, §4.3, §6, §7, §11.5, §12.1, §13.1 갱신 | 적자 회사가 Kafka·Flink부터 짓고, 센터 증설 판단(구 CH29)이 센터 10개 이후에 오는 등 성장 순서와 충돌. 이전 회차 번호는 ADR-0005 매핑표 참고. ADR·evidence·이력 행의 번호는 당시 번호 그대로 둔다 |
| 1.7 | 2026-12-06 | §9.6 문체 윤문 파이프라인 추가(im-not-ai `humanize-korean` + `tools/blog/prose_guard.py`), §9.3에 AI 문체 항목, §11.2 DoD에 가드 통과 항목. 회차 제목 4개 변경(CH12, CH19, CH20, CH22) | 저자가 연재 글의 AI 티를 줄이는 파이프라인을 요청. 윤문이 숫자·표·코드·검토 표시를 바꾸지 못하게 결정적 가드를 둠. 제목은 성장 서사(ADR-0005)와 P1 규모에 맞춤 |
| 1.8 | 2026-12-06 | §9.3 글쓰기 규칙 3개 추가: 본문 수치 반올림(정확한 값은 저장소), 메타 설명 줄이기, AI 사용 표기 한 줄 | 저자 피드백 (CH01 원고 검토) |
| 1.9 | 2026-12-06 | 회사 이름을 Relay Logistics에서 Sangja Logistics로, 블로그 경로를 `series/sangja-logistics/`로 변경 (ADR-0006). Jira 라벨, GitHub 저장소, 로컬 폴더는 승인 뒤 변경 | 같은 업종의 실존 회사(런던 택배 스타트업 Relay)와 이름이 겹침 |

새 변경 사항은 이 표와 관련 ADR에 기록한다. 이미 발행한 글의 사실관계를 수정해야 한다면 정정 시각과 이유를 해당 글에도 표시한다.

---

**최종 원칙:** 복잡한 시스템을 만들 수 있다는 사실보다, 어떤 문제에 어떤 복잡성이 필요한지 판단하고 그 선택의 결과를 재현 가능하게 증명하는 것이 이 연재의 목적이다. Sangja Logistics는 실제 물류회사의 비공개 구현을 모방하는 프로젝트가 아니라 공개 지식, 가상의 물리 환경, 직접 작성한 코드와 검증 가능한 실험으로 하나의 산업 시스템을 이해하는 과정이다.
