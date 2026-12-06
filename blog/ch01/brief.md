# CH01 Brief — 데이터 엔지니어가 물류회사를 창업한다면

> 명세: [`docs/plan/chapters/ch01.md`](../../docs/plan/chapters/ch01.md) · Jira DEV-679 · 작성 2026-11-30

## 목표
Sangja Logistics의 사업 정의, 범위, 성장 가정, KPI, 목표 아키텍처를 문서로 고정한다. 이후 29개 회차가 이 문서들을 전제로 쓴다.

## 핵심 질문
물류회사의 경쟁력은 데이터 기술과 어떤 방식으로 연결되는가?

## 이번에 모르는 것 3가지 (AI 초안을 저자가 2026-12-02 그대로 확정)
1. 3PL은 무엇으로 돈을 버는가? 요금 구조(입고·보관·출고·부자재·반품)와 원가 중 데이터가 실제로 바꿀 수 있는 항목은 무엇인가?
2. 하루 1,000건과 300,000건은 시스템 요구가 어떻게 다른가? 처리량 말고 무엇이 달라지는가 (정합성, 팬아웃, 격리, 신선도)?
3. KPI 사이의 trade-off는 어디서 생기는가? 예: On-time ship rate를 올리면 picking productivity와 cost per order는 어떻게 움직이는가?

## 현재 상태
- 저장소: 헌법과 회차 명세만 있다 (`29a752a`). 코드는 없다
- 선행 회차: 없음

## 구현 범위 (문서 회차 — 헌법 §11.1)
| 산출물 | 경로 |
|---|---|
| 사업 정의·가정·KPI·요금/원가 구조 | `docs/domain/business.md` |
| 성장 프로필 P0/P1/P2 | `configs/profiles/*.yaml` |
| 시스템 컨텍스트·목표 아키텍처 | `docs/architecture/context.md` |
| 프로필 일관성 검사 | `tests/profiles/check_profiles.py` |
| P0 요금·원가 가정과 단위 경제성 | `configs/economics/p0-unit-economics.yaml`, `tests/economics/check_unit_economics.py` |
| README 갱신 | `README.md` |

## 비목표
- 제품 코드, API, DB 스키마 (CH03 이후)
- 정산 모델·주문별 원가 배분 구현 (CH29)
- 상태 머신·bounded context 상세 (CH02)

## 테스트 계획
- 3개 프로필의 단위·계산 일관성, 성장 단조성 검사 (`uv run tests/profiles/check_profiles.py`)
- 반례를 넣어 검사가 실패를 잡는지 확인

## 증거 요구사항
- `docs/evidence/ch01-profile-consistency.md`, `ch01-unit-economics.md`: 명령, 환경, 원출력, 반례 결과
- 수치 분류 레코드 (`business.md` §9)

## 예상 그림
1. 물리 흐름 + 데이터 피드백 루프 (`context.md` §2)
2. 성장 규모 표 P0/P1/P2 (`business.md` §5)
3. 범위 선택 3축 비교표 (`business.md` §3)

## 계획과 현재 상태의 차이
- 헌법 §8.1은 증거를 `blog/chNN/evidence.md`에 두지만, Jira 체크리스트와 CLAUDE.md 회차 흐름은 `docs/evidence/`를 쓴다. 이번 회차는 원본을 `docs/evidence/`에 두고, `blog/ch01/evidence.md`에는 링크만 둔다
- 헌법 §2.2의 P1/P2 "일 이벤트 대략" 값은 계산값(990,000 / 9,900,000)과 1% 다르다. 반올림 표기라서 수정하지 않았다
