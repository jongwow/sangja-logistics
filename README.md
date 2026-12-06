# Sangja Logistics

> **Engineering a Logistics Company** — 데이터 엔지니어가 물류회사를 만든다면.
> From a single order to an intelligent logistics network.

가상의 3PL 물류회사 Sangja Logistics의 주문·재고·창고 작업·출고·반품 시스템을 만들고, 그 데이터로 피킹·인력·재고·물류 네트워크를 최적화하는 과정을 설계·코드·실험으로 기록하는 연재 프로젝트입니다.

- 연재: [jongwow.kr/series/sangja-logistics](https://jongwow.kr/series/sangja-logistics) (준비 중)
- 계획: [`docs/plan/constitution.md`](docs/plan/constitution.md) · 회차 명세: [`docs/plan/chapters/`](docs/plan/chapters/)

## 현재 상태

CH01(사업 정의·가정) 진행 중. 제품 코드는 아직 없습니다. 각 회차의 구현과 증거는 `chapter-NN` tag로 고정됩니다. tag가 없는 기능은 아직 존재하지 않습니다.

| 문서 | 내용 |
|---|---|
| [`docs/domain/business.md`](docs/domain/business.md) | 사업 정의, 범위·non-goals, 성장 프로필, 주문 흐름, KPI, 요금·원가 구조 |
| [`docs/architecture/context.md`](docs/architecture/context.md) | 시스템 컨텍스트, 피드백 루프, 목표 아키텍처, 단계별 도입 |
| [`configs/profiles/`](configs/profiles/) | P0/P1/P2 가상 workload 프로필 |
| [`configs/economics/`](configs/economics/) | P0 요금·원가 가정 (가상, KRW) |

```bash
# 프로필 단위·계산 일관성 검사 (uv 필요)
uv run tests/profiles/check_profiles.py
# P0 단위 경제성 계산
uv run tests/economics/check_unit_economics.py
```

| 시즌 | 회차 | 주제 |
|---|---|---|
| 1 | 01~04 | 물류회사를 설계하다 (P0 전) |
| 2 | 05~11 | 물류센터를 움직이는 시스템 (P0) |
| 3 | 12~16 | 데이터로 흑자를 만들다 (P0) |
| 4 | 17~19 | 물류센터를 늘리다 (P0에서 P1) |
| 5 | 20~25 | 물류 데이터 플랫폼을 구축하다 (P1) |
| 6 | 26~30 | 데이터로 네트워크를 운영하다 (P2) |

## 원칙

- 모든 수치는 가상·시뮬레이션·실측·공개 사례를 구분해 표기합니다.
- 실제 기업의 비공개 시스템을 재현했다고 주장하지 않습니다.
- 라이선스: 미정 (정해지기 전까지 All rights reserved).
