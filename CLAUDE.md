# CLAUDE.md

연재 프로젝트 **Engineering a Logistics Company** (가상 3PL Sangja Logistics)의 코드·설계·실험 저장소.

## 읽는 순서 (토큰 절약)

1. `docs/plan/constitution.md` — 헌법. 전체를 매번 읽지 말고 필요한 장만 (§2 도메인, §3 설계 기준, §8 저장소 운영, §10 AI 프로토콜)
2. `docs/plan/chapters/chNN.md` — **현재 회차 파일 하나만**
3. `blog/chNN/brief.md`, `notes.md` — 현재 회차 진행 맥락

계획과 구현이 다르면 코드·테스트·실험이 진실이다. 차이는 숨기지 말고 ADR(`docs/adr/`)과 헌법 §13.4 변경 이력에 기록한다.

## 사람 / AI 경계 (헌법 §10.5)

이 연재는 저자가 직접 구현하며 배우는 과정이다.

- **AI가 작성하지 않는다:** 도메인 모델, 불변 조건, 핵심 트랜잭션·동시성 로직, 실험 설계, 글의 판단 문장. ★ 대표 글의 핵심 코드
- **AI가 맡는다:** 스캐폴딩, 인프라·빌드 설정, 보일러플레이트, 테스트 확장·반례 탐색, 출처 조사, 검수(§10.4), 도표 초안
- 핵심 로직 구현을 요청받아도 먼저 이 경계를 확인한다. 저자가 명시적으로 위임하면 따른다

## 회차 흐름

```
① research/design  blog/chNN/brief.md (모르는 것 3가지 포함) + notes.md + references.md
② build/verify     구현 → 테스트 → docs/evidence/ → tag chapter-NN (tag/push는 저자 승인)
③ write            jongwow-blog-v2/content/series/sangja-logistics/NN-slug.md (draft: true)
   ③-b humanize     헌법 §9.6: /humanize-scan → /humanize-korean(AI 문장만) → tools/blog/prose_guard.py exit 0
④ review           §10.4 검수 + §11.3 평가표 → Critical/Major 0건 → Jira In Review
```

- 원고는 이 저장소가 아니라 블로그 저장소(`~/workspace/jongwow-blog-v2`)에 쓴다. 그 레포의 CLAUDE.md 규칙(KaTeX `\$`, 위키링크 등)을 따른다
- 미실행 결과는 미실행으로 쓴다. 수치를 추정해 채우지 않는다
- 폴더는 필요할 때 만든다. 빈 미래 모듈을 미리 만들지 않는다

## Git

- `main` = 누적 동작 프로젝트. 기능 브랜치 `chapter/NN-slug`
- `chapter-NN` tag는 immutable. 수정은 `chapter-NN-r1` + 정정 기록
- 발행된 migration은 수정하지 않고 새 migration을 추가한다

<!-- JIRA-LINK:START -->
## Jira 연동 (jongwow-jira 하네스)

이 레포 = DEV `proj:sangja-logistics`. **Jira 가 할 일의 SoT** — 로컬 md 는 맥락 문서다. 규약·필드·prefix 맵: `~/workspace/jongwow-jira/docs/jira-runtime.md` (추측 금지, 여기 복사 금지 — 드리프트).

**시키지 않아도 Jira 먼저**:
① 방향 질문·세션 시작 → 열린 티켓 조회. **로컬 md 만 보고 답하지 않는다**
② 착수 → 활성 스프린트에 편성(밖이면 add — `jira-runtime.md` §착수 시 스프린트 편성) 후 `In Progress` 전이. 티켓 없으면 `/capture` 부터
③ 진행 중 발견 → 즉시 `/capture`. md 에 TODO 금지
④ 완료 → **`In Review` 전이** + 코멘트 **무엇을 왜 / 판단 근거 / 남은 것·막힌 것** (한 줄 금지. 미검증은 미검증이라고 쓴다)
　　**`Done` 은 사람이 산출물을 읽은 뒤에만.** 에이전트가 대신 판단하지 않는다 — 나가는 조건은 `jira-runtime.md` §`In Review` 의 정의. 유일한 예외는 같은 문서 §증거만으로 Done 의 블록에 적힌 유형이다(훅이 다시 계산해 판정한다, `DEV-693`)
⑤ 세션 마무리 → 바뀐 상태가 Jira 에 반영됐는지 확인

열린 티켓: `project = DEV AND labels = "proj:sangja-logistics" AND statusCategory != Done ORDER BY priority DESC`
— 제목 prefix(`[CALTO]` 등)로 JQL 검색 금지. 조회 SoT 는 `labels`.

커밋: 브랜치는 **세션 단위**이고 `/session-start` 가 만든다 — worktree 를 켠 레포(`jira-runtime.md` §세션 worktree)는 `EnterWorktree` 로 세션 worktree 에 들어가 `worktree-*`, 나머지는 `session-YYYY-MM-DD` 다 (티켓 단위가 아니다 — 한 세션에 티켓이 여럿이다). 브랜치에 키가 없어 훅이 아무것도 안 하므로 **제목에 직접 `(DEV-123)`** 을 넣는다. 키는 사람·grep 용 — Jira 패널엔 안 뜬다(GitHub 연동 없음).
훅이 도는 옛 브랜치(`DEV-NNN-slug`)에선 제목이 72자(문자 수)를 넘으면 키가 **제목이 아니라 본문 끝 `Refs: DEV-123` 트레일러**로 붙는다 — **확인은 제목이 아니라 `git log -1` 전문으로 한다.** 제목에 없다고 훅이 실패한 것이 아니다 (`DEV-113`).
모델: Jira 운영은 Sonnet / 스킬 설계·구조 재검토는 Opus.
<!-- JIRA-LINK:END -->
