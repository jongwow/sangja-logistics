# CH01 References

> 첫 확인일은 2026-11-30이고, 이때는 검색 결과의 제목과 URL만 확인했다. 원문 대조는 2026-12-01에 했다(아래 "원문 확인 결과").
> 분류는 헌법 §12.3을 따른다. 벤더 블로그는 구조를 참고하는 데만 쓴다. 단가를 시장 가격으로 인용하지 않는다.
> 판정: ✅ 원문이 주장을 뒷받침 · ◐ 일부만 뒷받침 · ✗ 원문에 없음 · ⛔ 접근 불가(403/500/JS 전용)

| ID | 자료 | 유형 | 원문 게시일 | 판정 | 주장 범위 / 쓰임 |
|---|---|---|---|---|---|
| R01 | [쿠팡을 움직이는 WMS 물류 기술의 비밀](https://news.coupang.com/archives/18754/) | 기업 공개 글 | 미확인 | ⛔ 403 | WMS와 물류 흐름의 공개 사례. **링크만 남긴다. 본문에서 인용하지 않는다** (저자 결정 2026-12-02) |
| R02 | [3PL·풀필먼트 뜻과 차이 (아임웹)](https://imweb.me/blog?idx=519) | 벤더 블로그 | 2026-09-23 | ✅ | 3PL = 물류 기능 일부·전부 외주, 풀필먼트 = 입고~반품 전 과정 통합 관리 |
| R03 | [The tech behind Amazon's fulfillment network](https://supplychain.amazon.com/blog/tech-behind-amazons-fulfillment-network) | 기업 블로그 | 미확인 | ⛔ 500 | 대규모 네트워크의 맥락. **링크만 남긴다. 본문에서 인용하지 않는다** (저자 결정 2026-12-02) |
| R04 | [3PL Pricing Guide 2026 (Red Stag)](https://redstagfulfillment.com/3pl-pricing-explained) | 벤더 블로그 | 2026-08-21 갱신 | ✅ | 요금 항목: setup & integration, receiving, storage, pick & pack |
| R05 | [3PL Fees and Rates Guide (GoBolt)](https://www.gobolt.com/3pl/3pl-fees-and-rates/) | 벤더 블로그 | 표기 없음 | ✅ | pick·pack·materials·fulfillment fee를 따로 받는 요금 중첩 경고. cost per order 비교 권고 |
| R06 | [3PL Pricing in 2026 (Extensiv)](https://www.extensiv.com/blog/3pl-pricing) | 벤더 블로그 | 2026-10-15 | ✅ | 설문 벤치마크. 원천은 The Fulfillment Advisor 「2025 Warehousing Market Report」(600+ 창고). R04가 인용한 W&F 2025 설문과 같은 계열로 보여 독립 출처가 아니다 |
| R07 | [1인 셀러의 물류 탈출기 (셀러나우)](https://sellernow.co.kr/post/508053) | 국내 블로그 | 2026-09-16 | ◐ | 요금 항목 보관료·입고료·출고료·추가 작업비는 맞다. "보관료는 CBM 기준"은 원문에서 **일부 업체의 CBM 과금이 팔레트 과금보다 유리할 수 있다**는 뜻이다. 업계 일반 규칙이 아니다 |
| R08 | [Buy with Prime — Analytics](https://buywithprime.amazon.com/knowledge-center/analytics) | 공식 문서 | 미확인 | ⛔ 403 | units per order 지표 사례. **링크만 남긴다. 본문에서 인용하지 않는다** (저자 결정 2026-12-02). 대체 근거: R09(예시 1.2 units/order) |
| R09 | [What Is An Order Profile? (Racklify)](https://racklify.com/encyclopedia/what-is-an-order-profile-fulfillment-definition-and-uses/) | 용어 사전 | 2026-09-23 (2026-10-09 갱신) | ✅ | 주문 프로필 = 물량·구성·주문당 평균 수량(중앙값, P90)·단일 SKU 비율. 인력 산정에 쓴다. **주문당 라인 수는 언급하지 않는다** |

## 찾지 못한 것
- 국내 3PL의 공개 원화 단가표 (검색 범위 안에서 찾지 못했다)
- 주문당 평균 라인 수의 공신력 있는 공개 통계. 프로필의 `mean_lines_per_order: 2`는 가정이다
- 노동 가동률 업계 평균의 원 출처. 아래 R15 참고

## 요금·원가 가정의 기준점 (2026-11-30 추가, 2026-12-01 대조)

| ID | 자료 | 유형 | 원문 게시일 | 판정 | 주장 범위 / 쓰임 |
|---|---|---|---|---|---|
| R10 | [2026년 최저임금 결정 (토스뱅크)](https://www.tossbank.com/articles/minimum-wage-2026) · [한국경제](https://www.hankyung.com/amp/2025071114181) | 2차 보도 | 표기 없음 / 2025-07-11 | ✅ | 2026 최저임금 10,320원/h (2025년 10,030원 대비 +2.9%). 두 출처가 일치한다. 1차 출처(최저임금위원회 고시)는 미확인 |
| R11 | [알스퀘어 물류센터 공급 '뚝'…임대료 반등 (물류신문)](https://www.klnews.co.kr/news/articleView.html?idxno=322307) · [같은 내용 (산업일보)](https://kidd.co.kr/news/247018) · [JLL Seoul Q2 2026](https://research.jllapsites.com/appd-market-report/q2-2026-logistics-industrial-seoul/) | 보도(리서치 재인용) · 리서치 요약 | 2026-08-13 / 2026-08-13 / 2026-08-14 | ✅ / ✅ / ◐ | 2026-12-02 대체 출처 조사. 물류신문·산업일보: "상반기 명목 임대료는 상온 물류센터가 평당 3만3,183원"(수도권, 알스퀘어 집계 재인용 — 원 리포트 미독). JLL: "Net effective rents in the SCA reached approximately KRW 32,900" — 단위(평/㎡)·상온 구분 없음. **기존 범위 3.2만~3.6만원은 폐기**: SPI/WRC 32,200원(seoulpi.io)은 여전히 403, JLL 36,100원은 원문에서 찾지 못했다. 참고: CBRE Seoul Q2 2026은 상반기 상온 명목 임대료 상승률 약 1.6%만 텍스트로 있고 수준은 차트 이미지 |
| R12 | [택배 비교 (데모데이)](https://demoday.co.kr/services/delivery) · [인천 천원택배 (경향)](https://khan.co.kr/article/202611032103045) · [우체국 소포 요금](https://m.epost.go.kr/mobile/guide/guideDeliveryPrice.jsp) | 비교 사이트·보도·공식 요금표 | "2026-04 확인" 표기(검색 요약) / 2026-11-03 / 시행일 미표기 | ⛔ / ✅ / ✗ | **2026-12-02 대체 출처 조사에서 2,800~3,500원을 직접 뒷받침하는 원문을 찾지 못했다 → 저자 가정으로 표기한다.** 우체국 공식 요금: 창구 ~3kg 4,000원·~5kg 4,500원, 방문접수 5kg 5,000원, 100개 이상 후납 10% 할인 — 범위보다 높아 상한 참고로만 쓴다. CJ·한진·롯데 공개 계약요금표는 찾지 못했다. 데모데이는 JS 렌더링이라 본문을 읽지 못했다. 검색 요약상 5kg 이하·월 100건 기준 한진·롯데 2,800~3,300원, CJ 3,000~3,500원이며 가격 상태가 "확인 중"이다. 경향: "일반 택배회사의 경우 일반 배송은 3500원, 당일 배송은 4400원 수준"(조건 미상의 비교 문장) |
| R13 | [품고 택배비 동결 (바이라인)](https://byline.network/2026/01/09_19298/) | 보도 | 2026-01-09 | ◐ | 두핸즈(품고)가 택배비 단가를 2023년부터 4년 연속 동결. 원화 단가는 없다. 택배비가 고객 청구 항목이라는 점은 "고객 부담 완화"로 **암시만** 된다 |
| R14 | [How to manage 3PL performance (Red Stag)](https://redstagfulfillment.com/how-to-manage-3pl-performance/) · [3PL fulfillment KPIs (Extensiv)](https://www.extensiv.com/blog/3pl-fulfillment-kpis-formulas-benchmarks) · [3PL performance metrics (DCL)](https://dclcorp.com/blog/3pl/3pl-performance-metrics/) | 벤더 블로그 | 2025-09-27 갱신 / 2026-08-25 / 2026-06-19 갱신 | ◐ | 주문 정확도: Red Stag "Aim for >99.7%, top-tier 99.9%+", DCL "업계 기준 >99%, 자사 >99.8%". Extensiv는 2025 WERC DC Measures를 인용해 order-picking accuracy 99.68%를 제시한다(2차 인용). **">99.5%"는 두 곳 모두 재고 정확도 기준이다. 주문 정확도 기준이 아니다** |
| R15 | [Warehouse labor utilization vs efficiency (Deposco)](https://deposco.com/blog/warehouse-labor-utilization-vs-efficiency/) · [Get the most out of your warehouse labor (Logistics Management)](https://www.logisticsmgmt.com/article/get_the_most_out_of_your_warehouse_labor/Labor_Management) | 벤더 블로그·업계지(스폰서) | 2026-06-29 / 2021-08-17 | ✗ | **두 원문 모두 "업계 평균 75~85%, 상위 85~95%"나 "8시간 중 6.5시간"을 담고 있지 않다.** Deposco에는 "80-85% utilization is doing very well"만 있다. Logistics Management는 Yale 스폰서 글이고, 링크된 PDF는 읽지 않았다. 75~85% 평균은 출처를 밝히지 않은 검색 요약에서만 보였다 |
