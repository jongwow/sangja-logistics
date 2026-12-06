# ADR-0006: 가상 회사 이름을 Relay Logistics에서 Sangja Logistics로 바꾼다

- Status: Accepted
- Chapter: CH01 (연재 전체)
- Date: 2026-12-06
- Context: 첫 헌법(DEV-677)이 회사 이름을 "Relay Logistics (작업명)"으로 정했다. 이름을 고른 근거는 남아 있지 않다. 검색해 보니 Relay는 런던의 이커머스 택배 스타트업 이름이다. 2025-02에 3,500만 달러 Series A를 받았고 누적 투자는 약 5,000만 달러다([TechCrunch](https://techcrunch.com/2025/02/26/europes-relay-pulls-in-35m-series-a-after-applying-asias-model-to-delivery)). 같은 업종에서 투자를 크게 받은 실존 회사와 이름이 같으면 독자가 가상 회사를 실제 회사로 오해할 수 있다.
- Constraints: 아직 발행 글과 `chapter-NN` tag가 없다. 바꾸는 비용은 지금이 가장 낮다.
- Options:
  1. Relay 유지. 비용은 없지만 실존 회사와 혼동할 수 있다
  2. 다른 이름으로 변경. 검토한 후보:
     - 뺀 후보: Tally(ERP Tally Solutions, 물류 AI 스타트업 Tally), Tote(미국 해운·물류 TOTE)는 같은 업종에서 이름이 겹쳤다
     - Zulu: 같은 날 한 번 적용했다가 저자가 되돌렸다
     - 남은 후보: Baton, Dock Nine, Ieum, Sangja
- Decision: 저자가 **Sangja Logistics**(상자)를 골랐다(2026-12-06). 바꾸는 범위는 전부다. 회사 이름, 블로그 경로 `series/sangja-logistics/`, GitHub 저장소, Jira 라벨, 로컬 폴더가 모두 대상이다.
- Name check: "상자물류"와 "Sangja Logistics"로 검색했을 때 같은 이름의 회사는 나오지 않았다. 간단히 검색한 결과이고, 상표와 등기는 조회하지 않았다.
- Consequences:
  - 뜻: 풀필먼트는 상자를 받고, 쌓고, 내보내는 일이다. 국내 독자는 이름의 뜻을 바로 알아본다.
  - 바꾸지 않은 것: 기술 용어 `outbox relay`/`polling relay`(CH10, CH21)는 회사 이름이 아니다.
  - 외부 변경(2026-12-06, 저자 승인):
    - GitHub 저장소: `jongwow/relay-logistics`를 `zulu-logistics`로 바꿨다가 다시 `sangja-logistics`로 바꿨다. 옛 URL은 GitHub가 새 URL로 넘겨준다
    - Jira 티켓 8개: 라벨을 `proj:sangja-logistics`로, 제목 앞 표시를 `[SANGJA]`로 바꿨다
  - 남은 것: 로컬 폴더 `~/workspace/relay-logistics`와 jongwow-jira의 라벨 매핑은 세션 밖에서 저자가 바꾼다.
