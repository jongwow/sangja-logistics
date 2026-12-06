# ADR-0006: 가상 회사 이름을 Relay Logistics에서 Zulu Logistics로 바꾼다

- Status: Accepted
- Chapter: CH01 (연재 전체)
- Date: 2026-12-06
- Context: 첫 헌법(DEV-677)이 회사 이름을 "Relay Logistics (작업명)"으로 정했다. 이름을 고른 근거는 남아 있지 않다. 검색해 보니 Relay는 런던의 이커머스 택배 스타트업 이름이다. 2025-02에 3,500만 달러 Series A를 받았고 누적 투자는 약 5,000만 달러다([TechCrunch](https://techcrunch.com/2025/02/26/europes-relay-pulls-in-35m-series-a-after-applying-asias-model-to-delivery)). 같은 업종에서 투자를 크게 받은 실존 회사와 이름이 같으면 독자가 가상 회사를 실제 회사로 오해할 수 있다.
- Constraints: 아직 발행 글과 `chapter-NN` tag가 없다. 바꾸는 비용은 지금이 가장 낮다.
- Options:
  1. Relay 유지. 비용은 없지만 실존 회사와 혼동할 수 있다
  2. 후보 이름으로 변경. 검토한 후보는 Baton, Dock Nine, Ieum, Tally, Tote, Zulu다. Tally(ERP Tally Solutions, 물류 AI 스타트업 Tally)와 Tote(미국 해운·물류 TOTE)는 같은 업종에서 이름이 겹쳐 뺐다
- Decision: 저자가 **Zulu Logistics**를 골랐다(2026-12-06). 바꾸는 범위도 전부로 정했다. 회사 이름, 블로그 경로 `series/zulu-logistics/`, GitHub 저장소, Jira 라벨, 로컬 폴더가 모두 대상이다.
- Name check: "Zulu Logistics"라는 이름을 쓰는 곳은 미국의 1대짜리 운송사 LLC와, 비슷한 이름의 아마존 배송 협력사(Zulu Logistix, Alpha Zulu Logistics) 정도다. 국내 검색에서는 같은 이름이 나오지 않았다. 간단히 검색한 결과이고, 상표는 조회하지 않았다.
- Consequences:
  - 이름에 붙일 수 있는 뜻: Zulu는 NATO 음성 문자의 Z이고, "Zulu time"은 UTC를 가리킨다. 이름의 의미는 저자가 정한다(미정).
  - Zulu는 남아프리카 민족의 이름이기도 하다. 영문판을 낼 때 이 점이 문제 될 수 있다.
  - 바뀌지 않는 것: 기술 용어 `outbox relay`/`polling relay`(CH10, CH21)는 회사 이름이 아니다.
  - 순서: 문서와 블로그 경로를 먼저 바꿨다. 저자 승인 뒤 같은 날 다음을 바꿨다.
    - GitHub 저장소: `jongwow/relay-logistics` → `jongwow/zulu-logistics`. 옛 URL은 GitHub가 새 URL로 넘겨준다
    - Jira 티켓 8개: 라벨 `proj:relay-logistics` → `proj:zulu-logistics`, 제목 앞 표시 `[RELAY]` → `[ZULU]`
    - jongwow-jira의 라벨 매핑
  - 로컬 폴더 `~/workspace/relay-logistics`는 세션 밖에서 저자가 옮긴다(미완).
