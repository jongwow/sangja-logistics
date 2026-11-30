# CH01 References

> 확인일은 모두 2026-11-30이다. 검색 결과의 제목과 URL만 확인했고 **원문 전체는 아직 읽지 않았다.** 글에 인용하기 전에 원문 게시일과 주장 범위를 다시 확인한다.
> 분류는 헌법 §12.3을 따른다. 벤더 블로그는 구조를 참고하는 데만 쓴다. 단가를 시장 가격으로 인용하지 않는다.

| ID | 자료 | 유형 | 원문 게시일 | 주장 범위 / 쓰임 |
|---|---|---|---|---|
| R01 | [쿠팡을 움직이는 WMS 물류 기술의 비밀](https://news.coupang.com/archives/18754/) | 기업 공개 글 | 미확인 | WMS와 물류 흐름의 공개 사례. 내부 설계로 추정하지 않는다 |
| R02 | [3PL·풀필먼트 뜻과 차이 (아임웹, 2026)](https://imweb.me/blog?idx=519) | 벤더 블로그 | 2026 (정확한 날짜 미확인) | 3PL과 풀필먼트 용어 구분 |
| R03 | [The tech behind Amazon's fulfillment network](https://supplychain.amazon.com/blog/tech-behind-amazons-fulfillment-network) | 기업 블로그 | 미확인 | 대규모 네트워크의 맥락. 수치는 인용하지 않는다 |
| R04 | [3PL pricing explained (Red Stag, 2026)](https://redstagfulfillment.com/3pl-pricing-explained) | 벤더 블로그 | 2026 (미확인) | 요금 항목: receiving, storage, pick & pack, setup/integration |
| R05 | [3PL Fees and Rates Guide (GoBolt)](https://www.gobolt.com/3pl/3pl-fees-and-rates/) | 벤더 블로그 | 미확인 | 요금 중첩(pick·pack·materials·fulfillment fee) 경고. cost per order 비교법 |
| R06 | [3PL pricing (Extensiv)](https://www.extensiv.com/blog/3pl-pricing) | 벤더 블로그 | 2026-10 갱신 표기 | 설문 기반 단가 벤치마크. 출처가 2차 자료다 |
| R07 | [3PL 비용 구조 (셀러나우)](https://sellernow.co.kr/post/508053) | 국내 블로그 | 미확인 | 국내 요금 항목: 입고료·보관료·출고료·추가 작업비. CBM 기준 보관료 |
| R08 | [Buy with Prime — Analytics](https://buywithprime.amazon.com/knowledge-center/analytics) | 공식 문서 | 미확인 | 주문당 평균 수량(units per order)을 운영 지표로 쓰는 사례 |
| R09 | [What Is An Order Profile? (Racklify)](https://racklify.com/encyclopedia/what-is-an-order-profile-fulfillment-definition-and-uses/) | 용어 사전 | 미확인 | 주문 프로필 정의(주문당 수량 분포, 단일 SKU 비율)와 인력 계획 용도 |

## 찾지 못한 것
- 국내 3PL의 공개 원화 단가표 (검색 범위 안에서 찾지 못했다)
- 주문당 평균 라인 수의 공신력 있는 공개 통계. 프로필의 `mean_lines_per_order: 2`는 가정이다

## 요금·원가 가정의 기준점 (2026-11-30 추가)

| ID | 자료 | 유형 | 원문 게시일 | 주장 범위 / 쓰임 |
|---|---|---|---|---|
| R10 | [2026년 최저임금 결정 (토스뱅크)](https://www.tossbank.com/articles/minimum-wage-2026) · [한국경제](https://www.hankyung.com/amp/2025071114181) | 2차 보도 | 2025-07 | 2026 최저임금 10,320원/h. 1차 출처(최저임금위원회 고시)는 미확인 |
| R11 | [수도권 물류센터 임대료 (SPI/WRC)](https://seoulpi.io/article/00586405680476876800) · [KB Think 물류센터 진단](https://kbthink.com/realestate/insights/research/250923-4.html) | 리서치 요약 | 2026 (분기별) | 수도권 상온 평당 월 3.2만~3.6만원. 기관마다 산정 방식이 다르다. 원문 리포트 미독 |
| R12 | [택배 비교 (데모데이)](https://demoday.co.kr/services/delivery) · [인천 천원택배 (경향)](https://khan.co.kr/article/202611032103045) | 비교 사이트·보도 | 2026-04 확인 표기 / 2026-11 | 소량 계약 건당 2,800~3,500원. 일반 택배 3,500원 수준 언급 |
| R13 | [품고 택배비 동결 (바이라인)](https://byline.network/2026/01/09_19298/) | 보도 | 2026-01-09 | 풀필먼트 사업자가 택배비를 고객 요금 항목으로 둔다는 사례 |
| R14 | [How to manage 3PL performance (Red Stag)](https://redstagfulfillment.com/how-to-manage-3pl-performance/) · [3PL fulfillment KPIs (Extensiv, WERC 2025 인용)](https://www.extensiv.com/blog/3pl-fulfillment-kpis-formulas-benchmarks) · [3PL performance metrics (DCL)](https://dclcorp.com/blog/3pl/3pl-performance-metrics/) | 벤더 블로그 | 미확인 | 주문 정확도 목표 >99.5~99.9%. WERC 2025 best-in-class 피킹 정확도 99.68%(2차 인용). 오류 정의가 출처마다 다르다 |
| R15 | [Warehouse labor utilization vs efficiency (Deposco)](https://deposco.com/blog/warehouse-labor-utilization-vs-efficiency/) · [Get the most out of your warehouse labor (Logistics Management)](https://www.logisticsmgmt.com/article/get_the_most_out_of_your_warehouse_labor/Labor_Management) | 벤더 블로그·업계지 | 미확인 | 노동 가동률 업계 평균 75~85%, 상위 85~95%. 8시간 중 6.5시간 생산(약 81%) 사례 |
