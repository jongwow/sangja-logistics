# ADR-0002: 출고 KPI의 분자·분모·사유·grain을 확정한다 (ADR-0001 보완)

- Status: Accepted
- Chapter: CH01
- Date: 2026-12-02
- Context: ADR-0001은 출고 약속을 수락 시점에 고정했지만 KPI 정의에 빈칸이 남았다. CH01 §10.4 검수가 다음을 지적했다. (1) Promise deferral rate의 분자가 "당일 약속을 받지 못한 주문" 전체라 분모(15:00 이전 수락 주문)와 대상이 다르다. (2) 사유에 비영업일이 없다. (3) "재고 부족 = 고객사 귀책"은 Sangja 재고 오차로 생긴 부족을 고객사 탓으로 돌린다. (4) On-time ship rate의 취소 제외 규칙, 다중 parcel 주문의 grain, 기간 귀속 규칙이 없다. (5) Inventory accuracy의 "버킷" grain이 없다.
- Constraints: ADR-0001의 결정(수락 시 `promised_ship_by` 확정, 사후 변경 금지)은 유지한다. 시간은 UTC로 저장하고 업무 일자는 `Asia/Seoul`로 계산한다.
- Options:
  1. Deferral 분자를 분모 대상으로 좁히고, 비영업일 수락 주문은 분모에서 뺀다 — 지표는 깔끔하지만 주말 주문의 지연이 보이지 않는다
  2. **Deferral 분자를 분모 대상으로 좁히고, 비영업일 수락 주문은 분모에 넣고 사유 '비영업일'로 분류한다** — 고객이 겪는 현실에 가깝다
  3. 현행 유지 — 분자·분모 불일치와 귀책 왜곡이 남는다
- Decision: 2번. 아래 정의를 헌법 §2.7과 `docs/domain/business.md` §7의 정본으로 삼는다.
  - **Promise deferral rate** = 15:00 KST 이전 수락 주문 중 당일 약속을 받지 못한 주문 / 15:00 KST 이전 수락 주문. 비영업일 수락 주문도 분모에 넣는다. 사유는 네 가지다: 고객사 미입고(고객사 귀책) / Sangja 재고 오차(Sangja 귀책) / 용량 부족(Sangja 귀책) / 비영업일
  - **On-time ship rate**: 취소된 주문은 모두 분모에서 뺀다. 주문 단위로 세고, 마지막 parcel까지 인계해야 성공이다. 기간 귀속은 `promised_ship_by`의 KST 날짜다
  - **Inventory accuracy**: 버킷 = SKU × location
- Consequences: 얻는 것 — 분자와 분모의 대상이 같아진다. 재고 부족의 귀책을 IMS 실사 결과로 가를 수 있다. 다중 parcel 주문과 기간 경계에서 집계가 하나로 정해진다. 포기하는 것 — 약속 시각이 지난 뒤 취소된 주문도 분모에서 빠지므로, 늦어진 주문을 취소로 처리하면 On-time ship rate가 좋아 보일 수 있다(지표 한계, 취소 건수를 함께 보고해 드러낸다). 재고 부족 사유를 둘로 나누려면 수락 시점에 IMS 가용 재고와 고객사 입고 예정을 대조해야 한다(CH05). lot 관리 상품의 정확도는 이 정의로 측정하지 못한다.
- Evidence: 없음 (정의 결정). 집계 구현과 테스트는 CH05 이후.
- Revisit when: lot 관리 상품을 도입할 때(Inventory accuracy 버킷에 lot 추가 검토). 약속 시각 이후 취소 비율이 의미 있게 커질 때. 고객사별 SLA 계약을 도입할 때.
- Supersedes: 없음 (ADR-0001 보완 — ADR-0001의 Decision 중 "사유를 재고 부족(고객사)과 용량 부족(Sangja)으로 나눈다"를 위 네 가지 사유로 대체한다)
