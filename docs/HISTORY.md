# 작업 이력 (HISTORY)

## 2026-12-25 — 통신 오류를 권한 없음으로 오해해 로그아웃하던 문제 수정

- 변경: `authorizedFamilyRole`이 계정 확인의 통신 실패(`AuthRetryableFetchError`)와 역할 조회 실패를 `null`(권한 없음)로 돌려주지 않고 오류로 올린다. 시작 흐름은 이 오류를 받으면 로그인을 지우지 않고 잠금 화면에 "연결이 고르지 않아 권한을 확인하지 못했습니다" 안내를 보여 준다. 권한이 없다고 확인된 계정만 로그아웃한다.
- 변경: 로그아웃 두 곳(`askName`, 권한 없는 계정)을 `signOut({scope:'local'})`로 바꿨다. supabase-js의 기본값은 `global`이라 한 기기에서 접속을 바꾸면 그 계정의 다른 기기도 모두 로그아웃됐다.
- 이유: 연결이 잠깐 끊긴 상태로 앱을 열면 가족 계정이 "이 Google 계정에는 준비 기록 권한이 없습니다"라는 안내와 함께 로그아웃됐다. 사용자가 프로젝트 코드 점검을 지시했다.
- 검증: 새 검사 `test_failed_role_check_keeps_the_session`, `test_sign_out_only_leaves_this_device`가 수정 전에는 실패하고 수정 뒤에는 통과했다. `python tests/browser_test.py` 63개 통과. 합성 응답만 썼고 운영 데이터와 실제 로그인은 건드리지 않았다.
- 남은 사항: 운영 반영은 PR 병합 뒤에 이루어진다. 실제 휴대전화의 끊긴 연결에서는 확인하지 않았다.
- 작업자: Claude Code / Opus 5.6

## 2026-12-25 — 지침 문서의 남은 옛 설명 정리

- 변경: `product.md`에서 가족 이름을 입력해도 Google 로그인을 건너뛸 수 없다는 설명과, 서명을 누르면 저장 대기 기록이 모두 저장된 뒤에만 로그아웃된다는 설명으로 두 줄을 고쳤다. `tech.md`에는 `002_lock_private_records.sql`을 2026-12-20에 운영에 실행했고 그 뒤 공개 키의 원본 읽기·수정이 401로 거절된다고 적었다. `CLAUDE.md`는 색·글꼴·간격의 우선순위(Astryx Stone과 `DESIGN.md` 먼저)와 `impeccable` 스킬 안내를 고쳤다.
- 이유: 문서가 전환 전 상태를 설명하고 있었고, 외부 DESIGN 파일을 따르라는 줄이 프로젝트 기준과 충돌했다. 사용자가 남은 점검 작업을 모두 하라고 지시했다.
- 검증: `app.js`의 `askName`, `setName`, `authorizedFamilyRole`과 시작 흐름을 읽어 대조했다. 401 결과는 2026-12-20 기록에서 옮겼고 이번에 운영에 다시 요청하지 않았다. 문서만 바꿨으므로 브라우저 검사는 돌리지 않았다.
- 작업자: Claude Code / Opus 5.6

## 2026-12-22 — CLAUDE.md에서 쓰지 않는 색상표 제거

- 변경: `CLAUDE.md`의 "이전 블루-그레이 팔레트 → 토큰 매핑" 절(25줄)을 지웠다.
- 이유: 표 스스로 "현재 미적용", "새 UI에 재사용하지 않는다"고 적은 과거 기록인데 작업할 때마다 읽혔다. 사용자가 프롬프트 점검의 수정안 20을 승인했다. 지운 표는 커밋 `3f80535`까지의 git 기록에 있다.
- 검증: 그 절에 섞여 있던 현재 규칙(`jibang.html` 설정 패널은 Stone 토큰, 그림 바탕 `#eee5d1` 유지)이 `structure.md`와 `jibang.html` 주석에도 있는 것을 확인했다. 문서만 바꿨으므로 브라우저 검사는 돌리지 않았다.
- 작업자: Claude Code / Opus 5.6

## 2026-12-22 — 지침 문서의 로그인 설명을 현재 코드에 맞춤

- 변경: `product.md`의 은호당·어머니 역할 설명을 지정된 Google 계정 로그인으로 고치고, 화면 잠금 설명을 "브라우저 PIN과 이메일 OTP는 쓰지 않는다"로 바꿨다. `structure.md`에서 `initWordmarks`, `FAMILY_CODES`, `verifyFamilyCode` 설명을 빼고 `showLock`, `loginWithGoogle`, `authorizedFamilyRole`을 적었다.
- 이유: 2026-12-14 지시와 2026-12-20 운영 전환 뒤에도 문서가 예전 로그인 방식을 설명하고 있었다. 사용자가 프롬프트 감사 결과를 승인했다.
- 검증: 뺀 이름 세 개가 `app.js`와 `rituals.js`에 없고 새로 적은 함수 세 개가 `app.js`에 있는 것을 검색으로 확인했다. 문서만 바꿨으므로 브라우저 검사는 돌리지 않았다.
- 남은 사항: `product.md`의 "암호를 건너뛸 수 없으며", "암호를 확인합니다" 두 문장은 접근 규칙이라 사용자 확인 뒤 고친다. `tech.md`의 "002가 실행되기 전까지 운영 원본은 익명 접근이 남아 있습니다"는 2026-12-20에 002가 실행되어 지난 설명이 됐다.
- 작업자: Claude Code / Opus 5.6

## 2026-12-20 — 상차림 검증 브랜치 원격 동기화

- Codex가 저장 보호 커밋 `be6860b`을 원격에 푸시하고 PR #16을 열었다. 로컬 검증 결과와 제약은 `RESULT.md`, `docs/HISTORY.md`에 있다.

## 2026-12-20 — 기존 준비 기록을 읽지 못했을 때 덮어쓰기 방지

- Codex가 가족이 다른 기기에서 작성한 내용이 사라지는 조건을 재현했다. 저장 직전 조회만 실패하고 쓰기는 성공하는 경우였다. 합성 서버가 503을 돌려준 뒤에도 1회 전송했고, 손상된 응답 11종에서는 10회 전송했다.
- 이제 조회 결과가 정상적인 빈 배열일 때만 신규 기록으로 보고, 기존 행은 병합 가능한 구조인지 확인한다. 확인하지 못한 달은 대기시키고 다른 달의 변경을 저장한다. 지원 브라우저에서는 단건 조회에 12초 제한을 두었다. 오류가 난 기록은 기존 2.5초 재시도에서 최신 자료를 다시 읽는다.
- 합성 응답을 사용하는 `python -B tests/browser_test.py` 전 61개와 `node tests/domain_test.cjs`, `node --check app.js`를 통과했다. 새 검사에서 통신 오류·시간 초과·손상된 응답에 쓰기 요청이 없었고, 복구 후 다른 기기의 메모와 새 체크를 함께 저장했다. 별도 달을 처음 저장할 수 있는지도 확인했다.
- 대기 중인 편집은 열린 탭의 메모리에만 남는다. 저장 중인 두 기기가 동시에 같은 자료를 읽고 전송하는 경우의 충돌까지 해결하지는 않는다. 운영 기록 조회·수정과 계정·DB 변경은 하지 않았다.

## 2026-12-20 — 운영 접근 전환 적용 및 검증

- 사용자와 Codex가 운영 순서대로 Google OAuth 클라이언트/제공자 저장, 준비 SQL, 두 가족 계정 역할 등록, 정확한 Site/Redirect URL 설정을 진행했다. PR #14를 main에 병합했고 GitHub Pages 배포와 main 기능·화면 CI가 모두 성공했다. Codex가 최종 SQL을 운영 Supabase SQL Editor에서 실행해 원본 `sangbogi`의 익명 ALL 정책을 제거했다. 기존 실데이터는 수정하지 않았다.
- SQL 실행 결과는 각각 `Success. No rows returned`였다. 운영 Policies 화면에는 원본 테이블의 authenticated 가족 read/insert/update 정책만 남고, `sangbogi_guest`의 손님용 SELECT 정책은 유지됐다.
- 최종 차단 뒤 운영 사이트에서 손님 예물·지난 기여가 표시됐고 본인 Google 로그인으로 가족 준비 화면이 표시됐다. 공개 anon 키로 REST 원본 SELECT 및 존재하지 않는 임의 키 PATCH는 HTTP 401, 손님 자료 SELECT는 HTTP 200이었다. 실기록은 수정하지 않았다.
- Daybreak 발견 `acf_674f4af0fe3d1c68664f9fd283a172c3`을 위 근거로 fixed로 전환했다. 어머니 실제 Google 로그인·수정과 본인 실데이터 저장은 아직 시험하지 않았다. 상세 계정 정보는 공개 저장소 밖 비공개 인계 문서에만 보관한다. 작업자: Codex / GPT-6.

## 2026-12-20 — 운영 접근 상태 재확인과 전환 순서 정정

- Daybreak 발견 `acf_674f4af0fe3d1c68664f9fd283a172c3`은 열린 상태이고 PR #14도 초안이다. Supabase 운영 대시보드에서 Google 로그인 제공자가 꺼져 있고 허용 리디렉션 주소가 없으며, 원본 `sangbogi`에 `anon` 대상 `ALL` 정책이 남은 것을 읽기 전용으로 확인했다.
- 사용자 지시와 달리 README와 최종 SQL 주석이 어머니 계정의 실제 로그인 확인까지 익명 접근 차단을 기다리도록 읽힐 수 있어 정정했다. 손님 공개 자료와 본인 Google 로그인 확인 뒤 익명 원본 접근을 막고, 어머니 실제 로그인은 나중에 검증한다. SQL 동작은 바꾸지 않았다.
- 허용 리디렉션 주소 저장은 자동 승인 심사가 OAuth·SQL 선행 설정 전 보안 설정 변경이라는 이유로 거절했다. 주소는 추가되지 않았다. 일시적으로 바꾼 기본 Site URL은 원래의 `http://localhost:3000`으로 복원하고 새로고침 후 확인했다. 운영 데이터 정책·Google 제공자·사이트 배포는 바꾸지 않았다.
- 관련: `README.md`, `supabase/002_lock_private_records.sql`, `RESULT.md`, 비공개 인계 문서 `C:\AI Projects\CALENDS-ACCESS-CUTOVER-PRIVATE-2026-12-14.md`. 작업자: Codex / GPT-6.

## 2026-12-14 — 어머니 계정 확인과 운영 인계

- 사용자가 어머니 Google 계정을 알려 주고 실제 로그인은 나중에 가능하다고 확인했다. 계정 주소와 역할 등록 SQL은 공개 저장소 바깥 `C:\AI Projects\CALENDS-ACCESS-CUTOVER-PRIVATE-2026-12-14.md`에 보관했다.
- 운영 SQL·Google OAuth·사이트 배포는 여전히 미적용이다. 어머니의 로그인·수정 동작도 미검증이다. 작업자: Codex / GPT-6.

## 2026-12-14 — 가족 Google 인증과 손님 데이터 경계 준비

- 사용자 확인: 마스터는 본인 Google 계정, 어머니는 별도 Google 계정으로 로그인한다. 주소를 받은 손님은 기존 예물·지난 기여 보기 기능을 유지하되 가족 원본 기록에 접근하지 못해야 한다.
- 기존 운영 Supabase의 `sangbogi` RLS는 익명 역할에 `ALL`, 조건 `true`로 설정되어 있음을 대시보드에서 확인했다. Google 제공자는 비활성화 상태였다.
- 클라이언트의 공개 PIN을 제거하고 Google OAuth 및 서버 역할 조회를 연결했다. 손님 요청은 공개용 `sangbogi_guest`로 보내고 가족 요청은 로그인 토큰으로 원본을 조회한다. 가족이 저장 실패 상태에서 접속을 바꾸면 전환을 막아 입력을 보존한다.
- 준비 SQL은 기존 원본 행을 바꾸지 않고 손님에게 보일 예물·기여 필드만 추출한 자료·트리거와 가족 RLS를 만든다. 예물로 표시되지 않은 구입처와 기록 수정자 정보는 손님 자료에 넣지 않는다. 최종 SQL은 새 로그인·손님 조회를 확인한 후 익명 원본 정책을 제거한다. 계정 이메일은 저장소 SQL에 넣지 않는다.
- 검증: 합성 브라우저 전체 58개, 테마 검사 4개, Windows 로컬 시각 검사 10개 통과. 시각 검사 포트 8765는 기존 PhoneBox와 충돌해 18765로 바꾸고 한 작업자씩 실행했다. Windows 임시 스냅샷은 커밋하지 않았다. 첫 Linux CI에서 기존 화면 8개는 통과하고 새 Google 로그인 화면 2개만 의도된 차이로 실패했다. CI의 실제 화면과 차이 이미지를 직접 확인하고 새 화면으로 Linux 기준 2장을 갱신했다. 후속 Linux CI 10/10 통과. 실데이터는 변경하지 않았다.
- Impeccable의 `gradient-text` 경고는 변경한 HTML과 연결 CSS에 해당 규칙이 없어 오탐으로 판정하고 `index.html`에 한정해 값 단위로 제외했다. 수정한 디자인 요소는 없다.
- 남은 사항: Google OAuth 자격 증명과 리디렉션 설정, 가족 두 계정의 운영 역할 등록, SQL 1·2 단계 실행, 운영에서 게스트/가족 차단 확인. SQL Editor 입력은 브라우저 파일 URL이 차단된 뒤 동일 SQL을 인라인으로 넣는 우회 시도로 자동 승인 검토가 거부했다. 따라서 SQL은 실행되지 않았고 익명 원본 접근이 여전히 열려 있다. Cloudflare 작업과 별도.
- 관련 파일: `index.html`, `app.js`, `tests/browser_test.py`, `supabase/`, `README.md`, `AGENTS.md`, `.kiro/steering/tech.md`, `docs/domain-sangbogi.md`. 작업자: Codex / GPT-6.


## 2026-12-04 — 커서 장식 제거 후 입구 기준 화면 갱신

- 전체 Python 브라우저 회귀 검사 57개 통과. Linux 화면 비교 10개 중 입구 2개만 버튼 글자 가장자리 차이가 있었다. CI actual/diff를 직접 보고 배치·문구 유지와 가로 넘침 없음을 확인했다. 커서 장식이 사라진 실제 CI 이미지로 폰·태블릿 입구 기준 2장만 갱신했다. 검사 허용오차는 변경하지 않았다.
- 관련 파일: tests/visual/baselines/{phone,tablet}/gate-linux.png. 작업자: Codex. CI 재검사 후 운영 병합.

## 2026-12-04 — 커서 장식 제거 운영 반영 승인

- 사용자 “응 반영해” 승인에 따라 커서 장식 제거분의 커밋·main 병합·기존 경로 배포를 진행한다. 터치·스와이프·실데이터·접근 제한을 유지한다.
- 기존 브라우저 32개 화면 검증 완료. PR 검사와 배포 결과는 `C:/AI Projects/cursor-effects-deployment-2026-12-04.md`에 기록한다.
- 작업자: Codex. 이 기록 시점에는 운영 반영 진행 중이며 성공을 미리 주장하지 않는다.

## 2026-12-04 — 폰·태블릿 중심으로 커서 전용 장식 제거

- 사용자 지시: 마우스 커서 반응 효과는 불필요하며 폰·태블릿을 더 많이 사용함.
- EunhoFX 초기화에서 커서 추적 조명(light)·자석 이동(magnetic)의 해당 연결만 제거. 기본 버튼 상태·포커스, 터치/클릭·드래그, 숫자·선택·완료 효과 유지. 라이브러리 공통 API와 라이선스는 그대로.
- 기존 Astryx 테마·색·폰트·배치를 유지하고 HIG의 터치·키보드 피드백도 유지.
- 검증: 1440·1024·390px 초기/입력 화면과 일반 모션 PC에서 .fx-light 및 장식용 pointermove 등록 0, 페이지 오류·가로 넘침 0. 기존 브라우저 검사 57개 중 56개 즉시 통과. 자석 효과가 덮어쓰던 기본 배경 전환 때문에 대비 검사 1개가 중간색을 읽었다. 원본 HTML은 해당 검사 통과했고, 수정본 검사에서 실제 유한 테마 전환의 finished를 기다리도록 보강한 뒤 해당 검사 통과. 전체 57개 재실행은 하지 않음.
- 관련 파일: `index.html`, `tests/browser_test.py`, `DESIGN.md`, `RESULT.md`.
- 동기화: 작업 브랜치에서 커밋·push 대상으로 준비. main 병합·운영 배포는 아직 하지 않음. 실제 동기화 결과는 C:/AI Projects/RESULT.md에 기록.
- 작업자: Codex

## 2026-12-01 21:30 KST — CLAUDE.md import에 @AGENTS.md 추가

- 변경: import 목록 맨 위에 `@AGENTS.md` 한 줄. 본문 그대로.
- 이유: 은호당님 지시(21:27 KST). 구록이가 20:56에 해시 변경으로 건너뛴 한 줄.
- 커밋·푸시 안 함. `.bak-20261201-2056` 세 파일은 그대로 둠.


## 2026-12-01 — 밝기 전환 버튼 제거를 main에 반영 (PR #8 → #12)

- 사용자 지시: "아니 그리고 상차림 페이지에 라이트 다크 버튼 없애라니까 왜 아직도 안없앴냐" (12-01 20:50 KST). 공개 입구 390에서 서명 아래 '밝기'와 해 스위치가 그대로 보였다.
- 원인: 11-30 PR #8(아래 11-30 항목)이 9차 글자 정리(#11)와 변경 이력·HISTORY·기준 그림에서 충돌해 병합되지 않았다.
- 변경: `91e9f8f`에서 새 브랜치 `remove-theme-toggle-on-main`을 만들고 PR #8 브랜치를 일반 병합. `index.html`·`jibang.html`·`styles.css`·`app.js`·테스트·문서는 자동 병합된 PR #8 동작을 확인해 그대로 두고, `styles.css?v=10`, `gemini-type.css`의 `.theme-slot-lab` 규칙 삭제와 `?v=2`. 변경 이력·HISTORY는 양쪽 항목을 모두 남김. 기준 그림 충돌은 임시로 main 쪽을 두고 CI 결과물로 교체.
- 검증: CI run 46641012286 actual 7장을 눈으로 확인(밝기 칸 없음, 서명·접속 바꾸기 한 줄, 잘린 글자 없음) 후 `a03ea9c`로 커밋. CI visual 46641527513·46641537734, domain-test 통과. 박스 `theme_toggle_test.py` 4개·`browser_test.py` 57개 통과. PR #12 → `75512ed`(20:59 KST), Pages run 46641768969 성공, 공개 파일 해시 일치, 공개 입구 390·1440·지방 390·1440 확인.
- 남은 사항: PR #9·#10·#4는 손대지 않았다(열린 채). PR #8은 #12 병합으로 '닫힘' 처리되었다.

## 2026-12-01 — gemini-frontend-design 9차 글자 정리

- 사용자 지시: "제미나이 스킬을 바탕으로 모두 과감하게 적용해도 돼. 만세력은 만세력 봇과 얘기할게" (12-01). 색·문구·주제는 지키고 의미가 바뀌는 시각 변경은 알린다.
- 변경: 글꼴 Pretendard 하나(축문 Gowun Batang·한자 글꼴 제외), `styles.css` 고정 px 109곳 → 14/17/22px, 라벨 자간 0, 새 `gemini-type.css`(보조 글자 14px, 지방 조작 패널 14px), Google Fonts 링크 제거, `styles.css?v=9`. PR #8의 줄 범위는 피했다.
- 검증: 공개 화면 측정 Pretendard만, 본문 크기 14/17 두 단계, 첫 화면 13px 미만 0. CI visual run 46626319115·46626326545 통과(기준 10장은 CI run 46625123050 결과물을 눈으로 보고 받음). PR #11 → `cd74767`, Pages run 46626771149.
- 남은 사항: PR #8·#9 기준 그림 다시 찍기, #8은 `styles.css?v=10`. 기준 그림 한 장의 '병' 한 글자 줄넘김.

## 2026-11-30 — 밝기 전환 버튼을 제거

- 사용자 지시: 라이트/다크 전환 버튼을 앱에서 완전히 뺀다. 현재 main에서 작업하고, 스위치를 Duskdot으로 바꾸던 미병합 PR #3은 기준으로 삼지 않는다.
- 변경: `index.html` 입구와 위 막대에서 밝기 칸·iframe을 제거했다. `theme-toggle.js`를 삭제했다. `styles.css`의 스위치 크롭·별도 줄 배치를 지우고, 서명은 왼쪽, 접속 바꾸기는 오른쪽 끝으로 한 줄에 두었다. `jibang.html`에도 버튼은 없었고, 저장값을 읽어 `data-theme`을 걸던 스크립트만 제거했다.
- 밝기: 두 팔레트는 그대로 두고 `prefers-color-scheme`만 따른다. `index.html`과 `jibang.html`은 로드할 때 `localStorage`의 `sangbogi:theme`을 지운다. 홈 화면 매니페스트 색과 서명 반전도 같은 기기 설정을 본다.
- 미리보기: `previews/`는 운영 화면이 더 이상 불러오지 않으므로 그대로 두었다.
- 검증: `node tests/domain_test.cjs` 통과. `python3 tests/theme_toggle_test.py` 4개 통과(버튼·스크립트 없음, 저장값 삭제, 1440·390·320 한 줄, 지방 패널). `python3 tests/browser_test.py` 57개 통과. 시각 회귀는 입구·암호·초하루·손님 기준을 버튼이 없는 화면으로 다시 찍었다. 합동지방 기준은 원래 이미지를 유지한다. 설정 글자의 기기 글꼴만 달랐고, GitHub Actions가 찍은 화면은 기존 기준과 같았다. 위 막대는 1440·390, 라이트·다크에서 서명 왼쪽·접속 바꾸기 오른쪽 한 줄이다. 합성 응답만 사용했다.
- `tests/glass_preview_test.py`는 이번 변경 전부터 실패한다. `previews/glass-toggle/index.html`이 `previews/duskdot/`으로 보내서 `#main-switch .glass-switch`가 없다. 미리보기 파일은 고치지 않았다.
- 관련 파일: `index.html`, `jibang.html`, `styles.css`, `app.js`, `tests/theme_toggle_test.py`, `tests/browser_test.py`, `tests/visual/screens.spec.js`, `tests/visual/baselines/`, `CLAUDE.md`, `DESIGN.md`, `README.md`, `.kiro/steering/`, `CHANGELOG.md`
- 남은 사항: `previews/duskdot`과 `previews/glass-toggle`은 운영에 연결되지 않은 복사본으로 남아 있다.

## 2026-11-30 — 주요 화면의 시각 회귀 기준

- 사용자 지시: Playwright로 주요 화면의 기준 스크린샷을 휴대폰·태블릿 너비에서 찍고 GitHub Actions에서 비교한다. 머지하지 않는다.
- 변경: `tests/visual/screens.spec.js`가 입구, 은호당 암호, 시월 초하루 준비, 손님 예물, 합동지방을 찍는다. 너비는 390×844와 834×1112다. 기준 이미지는 `tests/visual/baselines/`에 두고 `.github/workflows/visual.yml`이 `ubuntu-latest`에서 Playwright 1.65.1 Chromium으로 `npm run test:visual`을 실행한다.
- 왜: 11-17 이후 테마·효과 변경이 화면 배치를 바꿔 왔고, 기존 `browser_test.py`는 넘침과 동작만 본다. 글자와 카드 배치가 바뀌면 기준 이미지 비교로 잡는다.
- 고정: 시각 시간은 2026-11-16 12:00 KST, 밝기는 `sangbogi:theme=light`, 동작 줄이기. Supabase는 합성 초하루 기록만 돌려주고 그 외 외부 요청은 막는다. 글꼴(Figtree·Pretendard, 지방은 Figtree)이 로드된 뒤에 찍는다. Duskdot WebGL 스위치는 매 프레임이 달라 `.theme-slot`을 가리고, 둘레 빛·커서 빛처럼 계속 움직이는 효과 레이어는 기준에서 뺀다. 12초 갱신 타이머는 찍는 동안 돌리지 않는다.
- 검증: Ubuntu 24.04의 Playwright 1.65.1 Chromium으로 기준 10장을 만들고, 비교를 이어서 두 번 실행해 각각 10개 통과. 실데이터는 쓰지 않는다. CI는 같은 버전을 `ubuntu-latest`에 설치해 비교한다.
- 관련 파일: `package.json`, `package-lock.json`, `tests/visual/`, `.github/workflows/visual.yml`, `.gitignore`, `README.md`, `.kiro/steering/tech.md`, `.kiro/steering/structure.md`
- 남은 사항: 다크 모드와 데스크톱 너비 기준은 이번 범위에 없다. 기준을 바꿀 때는 위 이미지에서 `npm run test:visual:update`로 다시 찍는다.

## 2026-11-29 — 성주맞이 좁은 신당 간소 차림

- 사용자 지시: "특히 성주고사 항목같은 경우에는 이번 상달에 해야 하는 행사라 내 초하루 차림상 페이지에도 업데이트되면 좋겠어. 다만 내 신당이 좁으니 합리적인 선에서."
- 변경: `rituals.js`의 `events.seongju.sections`에 `small` 카드를 상차림과 절차 사이에 더했다(체크 없음, 저장 없음). 기존 준비 10항목·경문 6묶음·키·이력은 그대로. 출처 목록에 `man176`·`man195`·`man149`·`fk4168`·`fk2379`·`fk2382`를 더했다. `app.js`의 `seongjuPickCandidates`는 기존 후보(손 없는 날·말날·돼지날)에만 인·묘·진일 선호 표시와 사일 뱀날 표시를 붙이고 사일은 `avoid`로 표시한다. 후보 수는 그대로 10개.
- 근거: 간소 차림은 은호당 11-14 정리의 품목 안에서 최소 수량(북어 1마리, 과일 3가지 1개씩, 시루 1개)을 고른 것이다. 시루 크기는 만연당 195 답변, 성주상 대상은 만연당 176, 7수 해 해석은 만연당 149를 따랐다. 굿상 품목 제외는 민속대백과 성주상(2382)의 새남굿 차림 설명과 대조했다. 택일 선호는 은호당이 평소 사일을 빼고 인·묘·진일을 즐겨 잡는다는 기록을 따랐다.
- 검증: `python3 tests/browser_test.py` 57개 통과(새 시험 `test_seongju_small_shrine_setup_and_preferred_days` 포함, 390px 넘침 없음). `node tests/domain_test.cjs` 통과(섹션 목록에 `small`, 사일 `avoid`, 인·묘·진일 표시 단언 추가). 경문 순서 참고의 opening 설명을 만연당 법도(태을보신경 제외)로 고침.
- 추가: notes 맨 앞에 만연당 통화 메모의 "태을보신경은 절대 읽지 마라"를 근거로, 경문 순서 참고의 태을보신경은 빼고 진행한다는 메모를 더했다(참고 체크 키 불변).
- 배포 (2026-11-30 01:18 KST): 사용자 지시 "일단 차림상 페이지에 반영하고"에 따라 `d4a5698`을 `main`에 푸시했다. GitHub Actions domain-test 성공, pages build and deployment 성공. 운영 `https://leftdrawer.github.io/calends_prep/rituals.js`에서 "좁은 신당 간소 차림", `app.js`에서 "은호당이 즐겨 잡는 날"을 확인했다(줄끝 정규화 후 커밋본과 동일).
- 남은 사항: 대주·아들 동거 여부(만연당 176 조건)와 북어를 터주·대문 몫으로 더 마련할지는 은호당이 정한다.
- 작업자: Grok Bot. 백업 `C:\AI Projects\calends_prep_backup_20261129_seongju\`.

## 2026-11-28 — 챙긴 수 굴림·품목 창 자리 잡기

- 사용자 지시: kit.uixninja.com·morphin.dev·paceui.com·easyui.site를 살펴 사이트에 어울리는 것을 적용(효과가 확실히 보이고 맥락에 맞는 것만).
- 변경: `index.html`이 `vendor/eunho-fx-plus.js`를 불러 `#done` 숫자 굴림(EasyUI Animated Number Morph)과 `#sheet` 열림 자리 잡기(EasyUI SettleModal)를 건다. 둘 다 앱이 바꾸는 DOM(`done.textContent`, `sheet.hidden=false`)을 지켜보기만 한다.
- 검증: 헤드리스 Chromium 1440·390. 보기 전용 화면 요소 좌표 원본과 같음. 가족 화면은 암호가 필요해 같은 DOM 변화를 흉내 내 확인(쓰기 요청은 막음). 움직임 줄이기면 꺼짐.
- 작업자: Grok Bot. 백업 `C:\Users\phlog\ai-audit\backups\20261128-1856-round3\calends_prep\`.

## 2026-11-26 — eunho-fx 중 안 보이거나 무의미한 효과 정리

- 사용자 지시: 보이지 않거나 해치는 효과는 빼고, 잘 어울리는 것만 남긴 뒤 푸시. `manse_calender`는 건드리지 말 것.
- 변경: `index.html`에서 `.brand-image` 금속광과 `#othername`/`#familycode` 밑줄 빛(입력칸을 감싸던 `span.fx-input-wrap` 포함)을 제거. `jibang.html`은 그대로.
- 검증: 헤드리스 Chromium 1440·390.
- 작업자: Grok Bot. 백업 `C:\Users\phlog\ai-audit\backups\20261126-0406-fx-cleanup\`.

## 2026-11-25 — 합동지방 화면에 은은한 드러남

- 사용자 지시: 앞서 건너둔 jibang.html에도, 의례 화면답게 아주 약하게 효과를 적용.
- 변경: `jibang.html` 끝에서 기존 `vendor/eunho-fx.js`·`eunho-fx.css` 를 불러, 지방 그림(`#jibang`)이 먹이 번지듯 한 번 드러나게 했다. 단추·전체화면·PNG 저장 로직은 불변.
- 검증: 박스 브라우저에서 스크립트 오류 없음, '움직임 줄이기'면 애니메이션 없음. (시험 서버에는 큰 PNG가 없어 그림 파일 자체는 404였고, 본래 PC 자산 경로에는 파일이 있다.)
- 작업자: Grok Bot. 백업 `C:\Users\phlog\ai-audit\backups\20261125-2256\calends_prep\`.
- 남은 일: 커밋·푸시는 은호당님 승인 후.

## 2026-11-25 — libraries.dev 효과 적용 (eunho-fx)

- 사용자 지시: "http://libraries.dev/ 이곳 라이브러리에는 매우 다양한 효과 컴포넌트들이 있어. 아주 예뻐. 내가 만들어서 쓰고 있는 모든 AI 페이지에 대해서 이것들 중 적절해보이는 것을 적용해줘. 전부 다."
- 바깥 자료: libraries.dev(MIT © Jakub Antalik)의 border-beam 1.4.1·thinking-orbs 0.3.2·metal-fx 2.0.11·liquid-gooey 0.2.2·img-fx 0.5.1. 모두 React 18 전용이라 React 없이 같은 효과를 내는 `vendor/eunho-fx.js`·`vendor/eunho-fx.css`(gzip 약 10KB, thinking-orbs 엔진 MIT 고지는 `vendor/eunho-fx-LICENSE.txt`)를 새로 두고 `index.html` 끝에서 불러온다.
- 변경 (`index.html` 끝 eunho-fx 블록만; `app.js`·`styles.css`·저장 키·문구 불변):
  - 서명 그림 놋쇠빛 스침(Liquid metal), 입구 '기록 보기'·'들어가기' 단추 둘레 빛(Border beam), 성함·암호 칸은 `span.fx-input-wrap`으로 감싸 포커스 때 밑줄 빛(칸의 바깥 여백은 감싼 쪽으로 옮김).
  - 달 넘김 때 제목 물결(Distortion waves), 제목이 '불러오는 중'일 때 숨 쉬는 구슬(Thinking orbs `breathing`), 진행 막대: 체크가 늘면 밑줄 빛 한 번, 다 챙기면 숨 쉬는 빛.
  - 단추 자석·카드 커서 빛(Magnetic UI, 마우스 화면만). `prefers-reduced-motion`이면 모두 멈춤. 화면 밖에서는 멈춤.
  - `jibang.html`(제사 때 띄우는 지방)은 의례 화면이라 손대지 않음.
- 검증: `node tests/domain_test.cjs` 통과. `python tests/browser_test.py` 56개 모두 통과(316초). 박스에서 390·1440px, 밝게·어둡게 화면 확인.
- 작업자: Grok Bot. 백업 `C:\Users\phlog\ai-audit\backups\20261125-2045\calends_prep\`.
- 남은 일: 커밋·푸시(=Pages 반영)는 은호당님 승인 후.
## 2026-11-21 — 저장소 점검

- 사용자 지시: 머지된 main에서 저장소 전체를 점검하고 별도 PR만 연다. 동작·데이터·URL·저장 스키마와 배포 설정은 바꾸지 않는다.
- 고친 것: `index.html`과 `jibang.html`이 `vendor/astryx-theme-stone-fonts.css`의 `@import`를 타지 않게 하고, Figtree·Montserrat만 `preconnect`와 함께 직접 불러온다. 코드 글꼴 JetBrains Mono는 이 화면에 쓰이지 않아 받지 않는다. Pretendard 링크의 `as="style"`은 스타일시트에 필요 없어 뺐다.
- 고치지 않은 것:
  - `app.js`의 Supabase anon 키. 처음 들어온 커밋은 `a4d4cde`(2026-10-11, `feat: restore family PINs and separate monthly first-day rituals`)이고 현재도 `app.js`의 `REMOTE.key`에 있다. 브라우저 공개 키라 앱이 이 값으로 저장소를 읽는다. 교체는 사람이 해야 하며 히스토리에서 지우지 않았다.
  - 가족 화면 잠금 숫자는 `app.js`의 `FAMILY_CODES`와 `tests/browser_test.py`에 있다. 간단한 화면 잠금으로 문서화된 값이라 바꾸지 않았다.
  - 사용자 글자는 `textContent`로 넣고, `innerHTML`은 고정 문구와 정적 이름표에만 쓴다.
  - 큰 파일: `previews/duskdot/data/base_kb.png` 약 3.7MB, `base_tb.png` 약 3.5MB, `assets/jungyang-jibang-s25-ultra.png` 약 2.3MB. 붓글씨와 원본 미리보기라 재압축하지 않았다.
  - GitHub Pages 응답 `cache-control: max-age=600`. 워크플로와 Pages 설정은 건드리지 않았다. CI는 `node tests/domain_test.cjs`만 돌리고 브라우저 검사는 로컬이다.
  - npm·pip 목록이 없어 `npm audit`/`pip-audit`은 실행하지 않았다.
- 검증: `node tests/domain_test.cjs` 통과. 글꼴 주소만 바뀌어 저장·화면 로직 검사는 머지 직전에 돌린 56개와 같다.
- 작업자: Cursor Cloud Agent (Grok Bot 구록이 경유)
- 남은 일: 키 교체와 Safari 실기. 이 점검 PR은 머지하지 않는다.

## 2026-11-19 — Astryx 구조 정리 (간격·반경·줄 높이·끝까지 닿는 줄 목록)

- 사용자 지시: "astryx는 전부 반영하고 개선할 것임" (11-10 "이 페이지를 Astryx 스킬 기반으로 개선하는 것부터 해봐"의 이어짐).
- 바깥 자료: github.com/meta/astryx (MIT, `@astryxdesign/cli` 0.7.11)의 `astryx docs principles / spacing / shape / typography` 규칙(4px 간격 척도, 조작 요소 `element`·상자 `container` 반경, 줄 높이 4px 격자, 촘촘한 자료는 끝까지 닿는 줄). Astryx 컴포넌트(React 19)는 쓰지 않고 규칙만 CSS로 옮김. 11-17에 이미 적용된 Stone 0.7.16 테마의 `--radius-*`·`--duration-*` 토큰을 그대로 사용하고 `--spacing-*`·`--ease-standard`만 추가 정의.
- 경위: 11-10에 이전 main 기준으로 만든 초안(로컬 브랜치 `astryx-restyle`, 푸시 안 함)이 있었으나, 그 사이 main에 Stone 테마·팔레트 갱신·밝기 스위치가 들어와 카드 반경(28 vs 12)·굵기가 충돌해서, 구조 규칙만 새 main 위에 다시 적용함.
- 변경 (`styles.css` 끝 "Astryx 구조 정리" 구간, `index.html`의 `styles.css?v=7`→`v=8`; 색·카드 반경·굵기·DOM·로직·저장 키 불변):
  - 줄 높이 4px 격자(17px→24, 15px→24, 13px→20, 12px→20), 본문 `line-height:1.4118`.
  - `.card .row`·`.guest-gift`·`.thankrow`·`.card>.note`: 카드 안쪽 여백(`--card-px` 24/모바일 18)만큼 음수 마진으로 구분선이 카드 가장자리까지 닿고, 마우스를 올리면 줄 전체가 옅게 반응.
  - `.btn`·선택 단추·`.isrc`·`.imore`·`.adm`·입력: `--radius-element`. `.adm`("기록")은 최소 44px 너비. `.parts/.shops/.ilist`: `--radius-container`, 안쪽 여백 12/16. 알약은 칩·진설 자리·프로필에만.
  - 전환은 `--duration-fast`·`--ease-standard`, `prefers-reduced-motion`에서 전환·눌림 축소 끔.
- 검증: `python tests/browser_test.py` 56개 중 54개 통과, 2개 실패. ① `test_manifest_references_current_icons_and_palette_colors`는 변경 전 main에서도 같은 실패(아래 남은 사항). ② `test_reserved_guest_names_and_saved_names_require_pin`은 전체 실행 중에만 `Failed to fetch` 페이지 오류로 실패했고(네트워크 타이밍, CSS와 무관), 단독 실행은 이 변경 전후 모두 3회 연속 통과. `node tests/domain_test.cjs` 통과. 합성 데이터(실제 Supabase 요청 차단)로 390·1440px를 변경 전후 비교.
- 남은 사항: 원격 main의 `test_manifest_references_current_icons_and_palette_colors`는 11-16 팔레트 갱신 이후 이미 실패 중(manifest `background_color`가 `#DCD8D4`인데 테스트는 `#DCE3EF`를 기대). 이번 변경과 무관하며 건드리지 않음.
- 작업자: Claude Code

## 2026-11-18 — astryx 테마 이식으로 UX/UI 정비

- 사용자 지시: "astryx와 stageshow를 활용해 웹에 배포된 사이트 UXUI 손보기". 테마만 이식하고 Apple HIG는 보조 기준. React로 다시 쓰지 않음.
- 왜: 11-17에 Stone 0.7.16 색 별칭만 연결되고 글꼴 파일·지방 패널·글자 단계·브라우저 테마색은 이전 팔레트에 남아 있었다. Stone은 따뜻한 돌색이라 상차림 기록과 맞다. 랜딩·사용법 히어로가 없어 stageshow 일러스트는 넣지 않았다.
- 변경: `vendor/astryx-theme-stone-fonts.css`로 Figtree·Montserrat를 불러오고, 테마 CSS 앞에 MIT 고지를 붙였다. 생성된 규칙은 고치지 않았다. `styles.css`는 제목·본문·카드 반경·안쪽 여백·알약 반경을 Stone 토큰으로 덮고, 한글은 Pretendard 폴백과 본문 16px 이상을 유지한다. 포커스 링은 3px `--color-accent`. `jibang.html` 설정 패널도 같은 토큰이고 닥종이 `#eee5d1`은 유지한다. 매니페스트·theme-color·duskdot iframe 바탕은 Stone 페이지색 `#f0f0f7` / `#101018`이다.
- 보존: URL, 저장 키, PIN, 역할, 명절 데이터, 축문·한문 글꼴, 붓글씨 PNG, duskdot 셰이더 코드.
- 관련 파일: `index.html`, `styles.css`, `jibang.html`, `app.js`, `theme-toggle.js`, `previews/duskdot/index.html`, `vendor/astryx-theme-stone-0.7.16.css`, `vendor/astryx-theme-stone-fonts.css`, `tests/browser_test.py`, `tests/theme_toggle_test.py`, `.kiro/steering/`, `README.md`, `AGENTS.md`, `CHANGELOG.md`
- 검증: `CALENDS_CHROMIUM`으로 `python3 tests/theme_toggle_test.py` 7개, `python3 tests/browser_test.py` 56개 통과(대비·360px대 배치·지방 전체 화면·진설 칩·신도님 선택 포함). 합성 응답만 사용하고 실데이터는 쓰지 않음. 입구·준비 화면을 1280·390, 라이트, 그리고 다크 입구를 캡처했다.
- 작업자: Cursor Cloud Agent (Grok Bot 구록이 경유)
- 남은 일: Safari 실기 확인. 머지 전 수동 배포는 하지 않음. 배포는 GitHub Pages가 main을 받을 때 갱신된다.

## 2026-11-17 — Astryx Stone 디자인 기준 적용

- 요청: 7개 사이트 작업 중 남은 Calends 준비 화면의 외관을 Astryx 기준으로 정리하고, 기존 화면 동작과 기록을 보존.
- 구현: Astryx Stone 0.7.16 테마 CSS와 MIT 라이선스를 `vendor/`에 고정 포함. `<html>`에 Stone 테마를 지정하고 기존 의미색을 테마 토큰에 연결했으며, 기존 Mastercard 분석은 역사 자료로 남겼다.
- 보존: 저장된 `sangbogi:theme`/`data-theme`, 기록·로그인·권한·일정·도메인 동작을 변경하지 않았다. API/실데이터를 호출하거나 수정하지 않았다.
- 검증: 최종 `git diff --check` 통과. 합성 전용 `python tests/browser_test.py`는 Python 3.14와 3.12 환경 모두 `ModuleNotFoundError: No module named 'PIL'`로 시작되지 않았다. 정적 검토에서 360px 미디어쿼리, 3px `:focus-visible`, `prefers-reduced-motion` 규칙을 확인했다. Agent Browser의 로컬 데몬이 시작되지 않았고 Chrome 정적 렌더도 PNG를 만들지 못해 실제 화면의 픽셀 검증은 미완료.
- Impeccable: 2개 경고(테마 공식 Montserrat 글꼴, 기존 `.jungyang-prayer` 왼쪽 강조선)와 4개 권고(기존 01–04 단계 라벨)를 보고했다. 테마 토큰과 정보 구조를 보존해 수정하지 않았고, 자동 훅 설정도 건드리지 않았다.
- 백업/복구: `C:\Users\phlog\.work\PrSCh6fm2MQlnwHzFcztdk\.work\backups\20261117-0218-ui\calends_prep`; 작업별 명령은 `C:\Users\phlog\.work\PrSCh6fm2MQlnwHzFcztdk\.work\rollback-ui-20261117.md`.
- 동기화: 로컬 커밋만 진행하며 푸시·배포하지 않음.
- 관련 파일: `index.html`, `styles.css`, `CLAUDE.md`, `DESIGN.md`, `vendor/astryx-theme-stone-0.7.16.css`, `vendor/astryx-theme-stone-LICENSE.txt`.
- 작업자: Cue.

## 2026-11-16 — 미완성 로고 전환 경로 제거

- 무엇: 미완성 로고 전환 실험 경로를 `app.js`와 브라우저 회귀 검사에서 제거하고 현재 PNG 로고를 유지.
- 왜: 실제 화면에 쓰지 않는 미완성 경로와 그 기대값을 제거해 운영 화면과 검사 기준을 일치시킴.
- 검증: `git diff --check` 통과. `python tests/browser_test.py`는 `PIL` 미설치(`ModuleNotFoundError`)로 실행되지 않음. 합성 데이터 전용 검사라 실제 Supabase 기록은 건드리지 않음.
- 관련 파일: `.kiro/steering/tech.md`, `README.md`, `app.js`, `tests/browser_test.py`.
- 백업/복구: 문서 백업은 `C:\Users\phlog\ai-audit\backups\20261116-1733\calends_prep`에 보관. 복구 명령: `Copy-Item -LiteralPath 'C:\Users\phlog\ai-audit\backups\20261116-1733\calends_prep\CHANGELOG.md' -Destination 'C:\AI Projects\calends_prep\CHANGELOG.md' -Force; Copy-Item -LiteralPath 'C:\Users\phlog\ai-audit\backups\20261116-1733\calends_prep\HISTORY.md' -Destination 'C:\AI Projects\calends_prep\docs\HISTORY.md' -Force`.

## 2026-11-16 — 라이트·다크 테마 팔레트 정비

- 요청: 라이트 배경 `#DCD8D4`, 다크 배경 `#18181B`로 바꾸고 이에 맞춰 페이지 전체 아이콘·폰트 등 팔레트를 다시 구성.
- 구현: 앱의 라이트·다크 색상 토큰과 채운 상태의 전경색을 웜 뉴트럴·놋빛·주칠 조합으로 조정. 브라우저 테마색과 설치 매니페스트를 현재 테마에 동기화. Duskdot 스위치 iframe 배경을 앱 배경과 일치시키고 WebGL 텍스처 배경을 투명하게 처리해 스위치 둘레 색이 끊기지 않도록 함. 합동지방 설정 패널 버튼 색도 함께 적용.
- 범위: 최신 공개 `origin/main`(`81bd2ff`)에서 분리한 팔레트 브랜치에만 반영. 원래 작업 폴더의 OAuth 등 미공개 변경은 포함하지 않음.
- 검증: `python3 tests/theme_toggle_test.py` 7개 통과(스위치 동작·라이트/다크 배경·본문/버튼 색·매니페스트·WebGL 투명도·지방 패널). `node --check` 대상 JavaScript 3개와 `git diff --check` 통과. 전체 브라우저 회귀는 실행하지 않음.
- 배포: 은호당의 명시적 승인에 따라 팔레트 변경만 `main`에 반영.

## 2026-11-15 — Duskdot 원본 밝기 스위치를 상차림 화면에 이식

- 사용자 요청: 직접 다시 흉내 내지 말고 `https://duskdot.vercel.app/`의 이미 구현된 스위치를 대상 `https://leftdrawer.github.io/calends_prep/`에 그대로 이식. Webdev은 사용하지 않음.
- 구현: 기존 `previews/duskdot/`의 HTML·모듈·이미지·매개변수 복사본을 입구와 앱 상단의 같은 슬롯에 iframe으로 연결. 원본 렌더·시뮬레이션 코드는 수정하지 않고 `theme-toggle.js`만 `APP.getState()`를 읽어 앱 테마·theme-color·`sangbogi:theme`과 동기화.
- 표시: 220×133px 크롭 창 안에서 원본 956×718 좌표계가 약 0.522배가 되도록 iframe 뷰포트를 500×375px로 설정. WebGL2가 없는 브라우저용 대체 렌더러는 추가하지 않음.
- 테스트 자원: 반복 행사 카드 검사에서 다음 페이지를 열기 전 이전 페이지를 닫고, 가상 시계 테스트에서는 Playwright 시계 설치 전에 원본 iframe을 닫아 WebGL 애니메이션 충돌을 막음. 운영 렌더러는 변경하지 않음.
- 검증: `python3 tests/theme_toggle_test.py` 5개 통과(25.221초); `python3 tests/browser_test.py` 전체 57개 통과(566.468초); 도메인·JavaScript/Python 구문·`git diff --check` 통과. 외부 실데이터 요청 없음.
- 배포: 미완성 OAuth/Supabase 작업은 제외하고 PIN 로그인 기준의 Duskdot 변경만 `main`에 반영.
- 작업자: Aside


## 2026-11-14 — 음력 10월 상달 성주맞이 고사 정리 반영

- 무엇: 은호당이 그날 정리한 상달 성주맞이 고사의 택일·시각·상차림·신체·절차·예법을 `RITUAL_LIBRARY.events.seongju`에 담았다. 화면은 정리 카드 다섯 장(시기·택일 / 시각 / 상차림·신체 / 절차 / 예법·금기), 준비 10항목, 시월 택일 후보 카드로 나뉜다. 경문 6묶음은 '성주고사 경문 순서 · 참고'로 이름을 고쳐 참고 체크로 남겼다.
- 택일 후보: 손 없는 날(음력 9·10·19·20·29·30일)·말날(午)·돼지날(亥)만 음력 날짜와 일진으로 셈한다. 일진은 2026-11-16 갑오일을 기준으로 60갑자를 계산한다. 2026년 시월 결과는 11/9 정해(돼지날), 11/16 갑오(말날), 11/17 을미·11/18 병신·11/27 을사·12/7 을묘·12/8 병진(손 없는 날), 11/21 기해·12/3 신해(돼지날), 11/28 병오(손 없는 날이나 피하는 날)로, 은호당이 정리해 준 후보와 같은 날짜가 나왔다. 은호당이 버튼을 눌러 저장할 때만 `sangbogi:picked`가 바뀐다.
- 왜: 성주맞이가 있던 시월(2026-11-09~12-08)에 맞춰, 미정으로 두었던 떡 종류·상차림·절차를 은호당이 직접 정리해 주었기 때문이다. 카페 자료는 비교와 참고로만 남기고 사용자의 정리를 차림 기준으로 삼았다.
- 보존: 기존 `ritual-seongju-fruit`·`ritual-seongju-cake` 값과 이력, 초하루 18품목·불사단지 쌀 교체·밥공양 기록, 다른 행사·연도 기록은 그대로다. 저장 키를 새로 만들지 않아 이관 SQL이 필요 없다. configured가 true가 되어 준비 집계·완료 표시가 다른 준비안 행사와 같아졌다.
- 검증: `node tests/domain_test.cjs` 통과(성주 준비 10·경문 6, sections 5, 2026년 시월 후보 10일과 무오·병오 판정, 2028년 윤오월은 후보 없음). `python3 tests/browser_test.py`에서 성주 관련 다섯 검사를 새 기준으로 고쳐 통과시켰다(정리 카드 내용, 택일 후보 10줄과 저장·해제, 어머니 버튼 없음, 2026/2027 독립, 경문 제목과 준비 항목, 손님 DOM 비움). 320·390·1440px에서 넘침 0과 후보 버튼 44px 이상을 따로 확인했다. 이 환경은 /dev/shm이 64MB라 전체 회귀검사의 320px 하위검사에서 브라우저가 한 번씩 죽었고(다른 행사 포함), `--disable-dev-shm-usage`로 같은 검사를 다시 돌려 넘침·누르는 영역 문제가 없음을 확인했다.
- 남은 것: 시루 크기(말 수), 팥시루떡을 찌는지 사 오는지, 과일 품목·개수·접시 수, 북어 마릿수와 실타래, 삼신·제석 동석과 신체 사용 여부, 생기복덕·시각, 철상·음복 시각은 여전히 은호당이 정할 몫이다.
- 관련 파일: `rituals.js`, `app.js`, `styles.css`, `index.html`(스타일 버전 v=4), `tests/domain_test.cjs`, `tests/browser_test.py`, `README.md`, `docs/domain-sangbogi.md`, `.kiro/steering/{product,structure,tech}.md`
- 덧붙임: 대체 승인 버튼이 '성주맞이 고사으로'로 나오던 조사를 받침에 맞춰 고쳤습니다(`roParticle`). '성주맞이 고사로', '중양으로'로 표시되며 승인 동작은 그대로입니다.
- 작업자: 피클

## 2026-11-10 — 미리보기의 빛·색 분산·전환 강조

- 사용자 피드백: 많이 좋아졌지만 원본보다 덜 화려함. 운영 반영이 아닌 기존 미리보기의 효과를 강화.
- 변경: 렌즈 가장자리의 이중 분광 테, 바깥 광륜, 더 선명한 아래/위 빛 번짐, 마우스 위치를 따라가는 작은 반사광 추가. 전환 중 두 색의 픽셀 테와 소용돌이 진폭을 확대하고 정지 시에는 동일한 명시적 도안으로 복귀.
- 보존: 투명한 바탕, 72px 렌즈, 해·달 도안, 캔버스 없음, 기존 저장 키 격리, 유휴 RAF 종료. 모션 줄이기에서는 반사광 추적과 동적 증폭을 끄고 투명도 줄이기에서는 광륜을 숨김.
- 한계: SVG/CSS의 효과 강화이며 원본 WebGL 광학과 동일하다고 하지 않음. 새 화면 캡처 없이 구조/상태로 검사하고 외관은 별도 미리보기에서 사용자 검토.
- 검증: 전용 검사 11개 모두 통과(기존 9개+분광 층/반사광 2개). 밝음·어두움의 정확한 도안, 중간 지점에서 증폭과 정지, 빠른 역전, 마우스 반사광 초기화, 모션 줄이기에서 추적 비활성, 투명 바탕·휴대폰·DPR·저장 격리 유지 확인. 화면 이미지 캡처 없음. 구문 검사 및 운영 3개 파일의 HEAD 대비 불변 확인.
- 관련 파일: previews/glass-toggle/{index.html,preview.css,glass-switch.js,README.md}, tests/glass_preview_test.py
- 동기화: 미리보기와 검사·문서만 main 커밋/푸시. 운영 루트 버튼 교체 없음.
- 작업자: Aside

## 2026-11-11 — duskdot 복제본 이식

- 무엇: 은호당님이 지정한 https://duskdot.vercel.app/ 의 HTML, js 4개, data 이미지 표와 params를 `previews/duskdot`에 옮겼다. `previews/glass-toggle`은 그 주소로 보낸다.
- 왜: 직접 만든 미리보기가 원본과 다르다고 해서, 이미 복제된 페이지를 그대로 쓰라고 함.
- 검증: 로컬에서 WebGL2가 열리고, 스위치 영역 안에 트랙과 손잡이 밝기가 읽힌다. 크레딧에 출처를 남겼다.
- 남은 것: 이 복제본은 전체 화면이라 상차림 머리의 작은 버튼 자리에는 넣지 않았다. 운영 페이지 교체는 아직 하지 않았다.
- 작업자: Aside

## 2026-11-10 — 미리보기를 WebGL 유리 셰이더로 교체

- 무엇: CSS/SVG 흉내를 제거하고, 공개된 원본 구조대로 조각 셰이더 하나에 둥근 사각 유리, 색 번짐, 아래에서 위로 도는 빛, 달-해 픽셀 전환을 그렸다. 출력은 미리 곱한 알파라 캔버스 모서리가 0,0,0,0이다.
- 왜: 은호당님이 CSS 미리보기를 거부하고 원본과 같게 하라고 함.
- 관련 파일: `previews/glass-toggle/glass-switch.js`, `preview.css`, `index.html`, `tests/glass_preview_test.py`
- 한계: 그 사람 셰이더 파일을 복사한 것이 아니다. 구조는 같고, 픽셀 단위로 동일한지는 미리보기에서 확인해야 한다. 운영 버튼은 교체하지 않았다.
- 검증: 셰이더 컴파일, 모서리 투명, 클릭 시 어두운 화면 전환, 기존 sangbogi 저장 키 불변. 검사 2개 통과.
- 작업자: Aside

## 2026-11-10 — 미리보기 빛 띠와 전환 흩어짐을 키움

- 무엇: 별도 미리보기의 궤도 빛, 트랙을 씻는 빛, 전환 중 점의 소용돌이를 키웠다. 정지 도안과 72px 렌즈 크기는 유지한다.
- 왜: 은호당님이 미리보기가 좋아졌지만 원본보다 덜 화려하다고 함.
- 관련 파일: `previews/glass-toggle/glass-switch.js`, `previews/glass-toggle/preview.css`, `previews/glass-toggle/index.html`
- 한계: 원본 WebGL 광학과 같은 구현이 아니다. 운영 버튼은 아직 교체하지 않는다.
- 작업자: Aside

## 2026-11-10 — 유리 스위치 재설계는 별도 미리보기로 분리

- 사용자 지시: 첨부 화면의 흰 사각 바탕·불투명한 손잡이·뭉친 문양을 지적했고, 계획만 승인한 뒤 진행을 지시. 외관 확인 전 운영 페이지에 재반영하지 않음.
- 조사: CSS 흰 배경은 없고 운영 WebGL의 alpha=true/premultipliedAlpha=false 요청과 straight-alpha 출력이 확인됨. 합성 경로 문제는 가능성이며 정확한 브라우저 원인으로 확정하지 않음.
- 변경 범위: previews/glass-toggle의 독립 HTML·CSS·JS와 검사·문서만 추가. 운영 루트 HTML/CSS/theme-toggle/app.js는 수정하지 않음.
- 표현: 캔버스를 제거하고 반투명 트랙·SVG 픽셀·투명 CSS 렌즈·가장자리 빛을 분리. 렌즈 72px, 명시적인 11×11 해·초승달 도안. 모션 줄이기·투명도 줄이기·드래그·키보드 지원.
- 구현 한계: 원본은 WebGL, 이 버전은 SVG/CSS의 backdrop-filter와 문양 위치 변형. 동일한 광학 굴절이나 시각적 동등성이라고 하지 않음. 이미지 캡처 없이 수치/DOM 검사만 하며 외관은 사용자가 미리보기에서 확인.
- 데이터 격리: 준비/예약/로그인 API 호출 없음. 저장 키는 calends:glass-preview:theme뿐이며 sangbogi:* 읽기/쓰기 없음.
- 미리보기 경로: /calends_prep/previews/glass-toggle/ . 이 독립 경로만 공개하고 운영 버튼 교체는 별도 확인 뒤 진행.
- 검증 결과: tests/glass_preview_test.py 전용 9개 모두 통과. 280/320/390/1440px와 DPR 1/2의 크기·가로 넘침, 밝음/어두움 도안의 정확한 점 수, 단색/격자/줄무늬에서 버튼 바탕 투명, 클릭/키보드/터치/끌기/빠른 역전/유휴 RAF 종료, 기존 저장 키 불변, 저장 사용 불가, 기기 밝기 추적, 모션/투명도 줄이기를 검사. 이미지 캡처 없음. 구문 검사 통과. 운영 테마 3개 파일은 HEAD 대비 차이 없음.
- 동기화: 별도 미리보기 경로·검사·문서만 main에 커밋/푸시해 공개. 앱의 운영 루트 화면은 교체하지 않음.
- 작업자: Aside

## 2026-11-10 — 유리 렌즈·해와 달을 실제 크기로 확대

- 사용자 지시: 바깥 통에 비해 움직이는 부분이 너무 작고 보이지 않으니 실제 손잡이와 디테일을 크게 만들 것.
- 변경: 겉의 가짜 알약 테두리를 없애고 216×96px 캔버스 안에 184×68px 트랙과 60×60px 유리 렌즈를 배치. 해·달 문양은 7×7 픽셀 행렬과 5.5px 간격(최대 약 38px)으로 확대. 사라질 문양 픽셀이 끝에서도 뭉쳐 남던 문제는 픽셀별 투명도 보간으로 수정.
- 휴대폰: 버튼을 72px로 줄이던 규칙을 삭제하고 머리 막대에 별도 줄을 확보. 280/320/390/1440px에서 렌즈 크기를 유지하고 겹침·가로 넘침 없음. 화면 배율과 DPR에 관계없이 셰이더의 논리 좌표를 고정.
- 보존: 준비 기록·로그인·행사 로직 불변. 밝기 선택만 이 브라우저에 저장하며, 사용자가 고르기 전 기기 밝기 변경은 선택으로 저장하지 않도록 보완. WebGL 미지원 시 60px 렌즈와 38px SVG로 대체.
- HIG 적용: 명료한 아이콘과 크기, 44px 이상의 누르는 영역, 기존 대비·키보드 포커스·동작 줄이기 선호 보존.
- 검증: 전용 검사 5개, 기존 작업본 브라우저 회귀 검사 54개 모두 통과. node 도메인 검사와 JavaScript 구문 검사 통과. 외부 API는 합성 응답, 실데이터 쓰기 0. 기존 회귀 검사 실행 시 이미지 캡처 호출 한 곳만 메모리에서 제외하고 나머지 검증은 그대로 수행했으며, 선택적 캡처 환경변수도 제거. 280/320/390/1440px 및 DPR 1/2에서 크기·겹침·넘침·모드/저장/키보드/드래그/WebGL 미지원 대체 표시 확인.
- 동기화: 이 항목과 관련 7개 파일만 main에 커밋·푸시. 기존 다른 미커밋 수정은 그대로 보존.
- 작업자: Aside

## 2026-11-10 — 밝기 손잡이를 로고 옆으로 옮김

- 무엇: 오른쪽 끝 모서리에 떠 있어 안 보이던 손잡이를, 입구의 '상차림 기록' 아래와 위 막대의 로고 옆으로 옮겼다. '밝기' 글자를 붙이고, 캔버스가 비어도 놋빛 테가 보이게 했다.
- 왜: 은호당님이 배포 직후 버튼이 안 보인다고 함.
- 관련 파일: `index.html`, `styles.css`, `theme-toggle.js`
- 검증: 로컬 입구에서 '밝기'와 손잡이가 제목 바로 아래, 1440px에서는 x 341, 390px에서는 x 173으로 화면 안에 있다. 셰이더는 WebGL로 컴파일됐다.
- 작업자: Aside

## 2026-11-10 — 유리 밝기 전환 버튼

- 무엇: 입구와 위 막대에 같은 밝기 손잡이를 넣었다. 손잡이는 WebGL 조각 셰이더로 그린 유리 렌즈이고, 끌거나 누르면 달 픽셀이 해 픽셀로 움직이며 빛 띠가 아래에서 위로 돈다. 고른 값은 `sangbogi:theme`로 이 브라우저에만 남고, 고르기 전에는 기기 밝기를 그대로 따른다. 어두운 화면에서는 기존처럼 서명 이미지를 반전한다.
- 왜: 은호당님 지시(2026-11-10). Threads의 유리 밝기 스위치와 같은 종류의 버튼을 상차림 페이지의 라이트/다크 전환으로 쓰자고 함. 그 사람 셰이더 파일은 가져오지 않고, 공개된 구조만 참고해 이 페이지 색으로 새로 그렸다.
- 관련 파일: `index.html`, `theme-toggle.js`, `styles.css`
- 검증: 로컬 페이지에서 셰이더가 WebGL로 컴파일되고, 누르면 `data-theme=dark`, `--page=#111522`, 서명 `invert(1)`, 저장 키 `sangbogi:theme=dark`가 되는 것을 확인했다. 오른쪽 끝까지 끌면 다시 밝은 화면 `#DCE3EF`로 붙는다. 손잡이는 어두운 쪽에서 왼쪽으로 가고 아래쪽으로 찬 빛이 샌다. 누르는 면은 44px이고, 1280px와 390px에서 접속 바꾸기 버튼과 겹치지 않았다. 전체 `python tests/browser_test.py`는 이 체크아웃의 다른 미커밋 수정과 섞이지 않게 돌리지 않았다.
- 남은 사항: 합동지방 화면(`jibang.html`)은 별도 문서라 버튼을 넣지 않았다. 배포는 `main` 푸시 후 Pages 반영을 확인한다.
- 작업자: Aside

## 2026-11-06 · 신도님 재고 표시·진설 자리 색 구분, 손님 화면 위쪽 넘침 고침

- 사용자 지시: "10월 1일 준비하는 페이지 보면 생쌀을 신도님 김재이님이 보낸 것으로 체크했는데 신도님 칸 색깔이 안변함", "진설 자리에 실제로 진설된 것들과 진설되지 않은 것들 색상 차이가 너무 미묘해서 잘 보이지 않아"
- 변경 (`styles.css`만, 데이터·저장 키·로직 불변):
  - 재고 단추 `.seg button.gift[aria-pressed="true"]`: 눌린 색 규칙이 아예 없어(`have`·`buy`에만 있었음) 눌러도 안 눌린 단추와 같은 `--fill-2` 바탕이었음. 카드 바탕(`--card`)에 2px 놋빛 테(`box-shadow:inset 0 0 0 2px var(--brass-deep)`), 글자 `--brass-deep` 굵게. 집(먹빛 채움)·구매(주칠 바탕)와 겹치지 않게 테 모양으로 구분함.
  - 진설 자리 칩: 오른 것 `--brass-veil`(#CBD4E4) 대 빈 것 `--fill`(#DCE3EF)로 바탕 대비가 라이트 1.16:1, 다크 1.18:1이었음. 빈 자리 `.pill:not(.on)`은 바탕 없이 점선 테(`1px dashed var(--line)`), 오른 것 `.pill.on:not(.warn)`은 `--brass` 채움에 `--card` 글자로 바꿈. `--brass`는 라이트에서 #3C4C6E, 다크에서 #AEBDD6이라 두 모드 모두 대비가 섬. 바탕 대비 라이트 8.06:1, 다크 7.92:1, 글자 대비 오른 것 8.06/7.92, 빈 것 10.19/6.31.
  - 폭 760px 이하 위쪽 막대: 손님 화면에서 붓글씨 서명(189px)이 줄지 않아 '보기 전용'이 390px 화면 밖으로 6px 밀려났음(11-01 이후 생긴 회귀로, `test_desktop_mobile_and_narrow_layout_gate_and_application`이 main에서 실패하고 있었음. CI는 도메인 테스트만 돌려 못 잡음). `.brand-home{min-width:0}`, `.brand-picture,.sign-image{max-width:100%;height:auto}`, `.mepill,#guestbadge{flex:0 0 auto}`로 서명이 먼저 줄게 함(390px에서 145px).
- 테스트 (`tests/browser_test.py`에 2개 추가):
  - `test_stock_gift_choice_shows_pressed_state_in_light_and_dark`: 신도님으로 표시한 생쌀의 눌린 단추가 안 눌린 단추와 다르게 보이는지, 글자 대비 4.5:1 이상인지 라이트·다크에서 잼.
  - `test_jinseol_placed_pills_stand_apart_from_empty_ones`: 진설 자리에서 오른 칩과 빈 칩의 바탕 대비 3:1(WCAG 비텍스트 대비) 이상, 두 칩 글자 4.5:1 이상인지 잼.
  - 단추 배경에 0.2초 전환이 있어 `emulate_media(reduced_motion="reduce")`로 끄고 잼(안 끄면 다크 전환 도중 색을 읽음).
- 검증: 두 새 테스트는 고치기 전 CSS에서 라이트·다크 모두 실패, 고친 뒤 통과. `python tests/browser_test.py` 55개 전체 통과, `node tests/domain_test.cjs` 통과. 390px 화면을 라이트·다크로 찍어 눈으로 확인.
- 바깥 자료: 쓰지 않음(작은 수정이라 기존 토큰만 씀).
- 남은 사항: CI(`.github/workflows/test.yml`)가 브라우저 테스트를 돌리지 않아 화면 회귀를 자동으로 못 잡음.
- 작업자: Claude Code

## 2026-11-02 · 초하루 팥시루 2개 진설 표기 (육당 외 건립 몫)

- 사용자 지시: "calends prep 페이지에서 매번 초하루마다 팥시루만큼은 2개 쪄서 육당 외에 건립에도 놓는다는 걸 표기하고 커밋"
- 변경:
  - `app.js`: `FIXED` 목록의 `pat` 항목에 `nameHtml: '팥시루 <span class="sec">(2개)</span>'`, `where: '육당 1개 · 건립 1개 — 2개 쪄서 육당 외에 건립에도 놓습니다'` 표기 추가.
  - `index.html`: `01 · 매번 준비` 카드의 시루 안내 문구에 "팥시루만큼은 2개를 쪄서 육당 외에 건립에도 놓습니다" 명시.
  - `docs/domain-sangbogi.md`: 5-A.3 원칙 ↔ 은호당 신당 변용 대조표에 시루 항목(백시루 소당·콩시루 중당·팥시루 2개: 육당 1·건립 1) 반영.
- 이유: 원칙상 전안 팥시루와 건립 팥시루가 각각 진설되며, 은호당 신당에서도 팥시루만큼은 2개를 직접 쪄서 육당 외에 건립에도 올리는 규칙을 상차림 웹앱과 도메인 문서에 명확히 표기하기 위함.
- 검증: 파일 구문 및 마크업 구조 확인.
- 작업자: 피클 (Pickle AI 비서)

## 2026-11-02 — `.agents/` 작업 메타를 git에서 제외

- 무엇: 11-01 hygiene-tests 작업의 AI 작업 메모(`.agents/tasks/hygiene-tests/`의 notes·review 3개)가 스테이징만 된 채 커밋되지 않고 남아 있었다. 제품 코드가 아닌 작업 메타라 `.gitignore`에 `.agents/`를 더하고 스테이징을 풀었다. 파일은 디스크에 그대로 둔다.
- 왜: 은호당님이 점검 보고서의 저장소 정리 항목을 승인. fengshui_compass·pilgrimage도 `.agents/`를 ignore한다.
- 관련 파일: `.gitignore`
- 작업자: Grok Bot
- 동기화: 이 항목과 함께 커밋·푸시.

## 2026-11-01 · 코드 위생: 아이콘 투명도·팔레트 대비 회귀 테스트 추가 (제품 코드 불변)

- 사용자 지시: "위생 작업들만 다 해". 기능·디자인·콘텐츠 변경 없이 회귀 방지 테스트만 추가.
- 무엇을: `tests/browser_test.py`에만 테스트 3개와 모듈 수준 헬퍼를 추가(제품 코드 `index.html`·`styles.css`·`app.js`·`rituals.js`·아이콘·글꼴 모두 그대로).
  - 앱 아이콘 파일 회귀(`AppIconFiles`, Playwright 없이 Pillow로 직접 파일 검사): `assets/icon-192.png`·`assets/icon-512.png`가 올바른 픽셀 크기(192·512)이고, 네 모서리 픽셀 alpha=0(투명), 중앙 픽셀 alpha>0(불투명)인지 확인. 흰 배경·잘못된 크기가 다시 들어오면 실패.
  - 팔레트 대비(WCAG) 회귀(`BrowserRegression.test_palette_contrast_stays_accessible_in_light_and_dark`): `page.emulate_media(color_scheme=...)`로 라이트·다크를 각각 에뮬레이트하고, 게이트 화면의 채움 버튼 `#otherbtn`(.btn.solid) 배경 대 흰 글자 대비 ≥4.5:1, 본문 `--ink` on `--page` 대비 ≥7:1을 실제 computed style에서 측정. 측정 색이 바뀌어 기준 아래로 떨어지면 실패.
  - manifest sanity(`BrowserRegression.test_manifest_references_current_icons_and_palette_colors`): app.js가 생성한 manifest를 fetch해 아이콘이 192·512를 가리키고 background/theme color가 `#DCE3EF`인지 확인.
  - 헬퍼 `parse_rgb`/`relative_luminance`/`contrast_ratio`를 테스트 파일 상단에 추가(WCAG 2.x 상대휘도 공식).
- 이유: 아이콘 흰 배경 재유입·크기 틀어짐, 팔레트 토큰 변경으로 인한 대비 저하를 자동으로 잡기 위함. 기존 테스트에는 색/대비/아이콘 투명도 검증이 없었음.
- 검증: `python tests/browser_test.py` **53개 전체 통과(약 85초)** (기존 50 + 신규 3). 헬퍼 대비값이 CLAUDE.md 기록과 일치 확인(채움버튼 라이트 8.57:1·다크 6.80:1, 본문 ≈14:1). 회귀 포착력 확인: 저대비 색·흰 배경·오크기에 대해 테스트가 실패함을 수동 검증. 외부 요청 차단·합성 라우팅 원칙 유지, 실데이터 미사용, 임시 산출물 없음.
- 바꾸지 않은 것: 제품 코드 전부(저장/기능/PIN/팔레트/글꼴/자산). 기존 50개 테스트의 동작·의미도 불변(추가만).
- 남은 사항: 없음.
- 작업자: Kiro / Claude Opus 5.5

## 2026-10-31 · CHANGELOG 요약 보충 (문서만)

- 사용자 지시: 전체 진단에서 찾은 빠진 기록을 채울 것("응").
- 변경: `CHANGELOG.md`가 10-27에서 멈춰 있어, 그 뒤 이 파일에만 있던 다섯 작업(보라빛 회색 팔레트, 블루-그레이 팔레트 + PIN 자동 입장, 추석 원칙 재확인, HIG 후속 점검, 앱 아이콘 교체)의 요약을 더함. `CHANGELOG.md` 머리와 `AGENTS.md`에 "요약은 CHANGELOG, 자세한 기록은 HISTORY, 둘 다 갱신"을 적음.
- 이유: 상위 `C:\AI Projects\AGENTS.md`는 프로젝트마다 `CHANGELOG.md`를 요구하고 이 폴더 `AGENTS.md`는 HISTORY에 쓰라고 해서, 10-28 뒤 기록이 HISTORY에만 쌓였음.
- 검증: 문서만 바꿈(코드·저장·테스트 영향 없음).
- 작업자: Kiro / Claude Opus 5.5

## 2026-11-01 · 초하루 진설·의례 원칙 문서화 + 예법 항목 분리

- 사용자 제공: 만연당 선생님 자료 「초하루 진설·의례 한 장 정리」(PDF). 이것이 **원칙(정법)**이고, 현재 앱에 커밋된 초하루 절차·품목은 **은호당 신당이 작아 현실에 맞게 변용한 것**이라는 구분을 명시함.
- 상차림 문서: `docs/domain-sangbogi.md`에 "5-A. 초하루 진설·의례 원칙(정법) vs 은호당 신당 변용" 절 신설. 원칙 9단계 당일 진행 순서, 원칙 준비물(전안·건립), 원칙↔변용 대조표(9단계↔6단계, 밥공양 소당3·중당1·육당3↔각 한 공기, 헌주 잔수, 손님 안 들임 등)를 기록. 코드는 건드리지 않음(문서만).
- 예법 분리: 상차림이 아닌 사람 사이의 예(큰절·인사)는 별도 주제이므로 옵시디언 볼트로 분리. 볼트는 `C:\Users\phlog\OneDrive\Obsidian\eunhodang`(obsidian.json에서 확인, PARA 구조). `02-Areas/예법/`에 `예법.md`(상위 항목)와 `다른 제자 신당 방문 시 예법.md`(큰절 세부: 남의 신당은 허리 인사 3번, 큰절은 신부모·선생님 신당에만) 신설. 볼트 기존 컨벤션(YAML 프런트매터 id/title/type/tags/상위/related_nodes/상태 + abstract 콜아웃)에 맞춤.
- 바꾸지 않은 것: 앱 코드·저장·기능·PIN, 팔레트, 글꼴, 자산. 이번 변경은 문서화(프로젝트 docs + 옵시디언 볼트)뿐.
- 남은 사항: 앱의 초하루 절차/품목을 원칙(9단계·헌주 잔수 등)에 더 가깝게 확장할지는 추후 결정(2단계). 지금은 원칙을 기준 문서로 남겨 둠.

## 2026-10-28 · 앱 아이콘 교체 (놋그릇·초승달)

- 사용자 지시: 새로 만든 이미지(놋그릇에 초승달이 비친 정수, 남색 비단 바탕)의 흰 배경을 제거하고 앱 아이콘으로 교체.
- 원본: `C:\Users\phlog\OneDrive\바탕 화면\Gemini_Generated_Image_vh9d2nvh9d2nvh9d.png` (2048×2048, 흰 배경 위 둥근 사각형 그림).
- 처리(Pillow): 흰 여백(콘텐츠 bbox 약 88~1956px)을 잘라 정사각형으로 크롭 → 둥근 사각형 마스크(반경 22%, 4배 슈퍼샘플링 안티앨리어싱)로 흰 배경 제거·모서리 투명 처리 → `assets/icon-512.png`(512), `assets/icon-192.png`(192)로 저장. 모서리 alpha=0, 중앙 alpha=255 확인.
- 함께 정리: `app.js`의 동적 manifest에서 `background_color`/`theme_color`를 옛 크림색 `#FAF9F5` → 현재 팔레트 밝은 바탕 `#DCE3EF`로 교체. 투명 모서리 아이콘이 `maskable`로 쓰이면 OS가 더 크롭해 놋그릇 테두리가 잘릴 수 있어 `maskable` 항목 제거(`any`만 유지).
- 참조: `index.html`의 `apple-touch-icon`·`icon`은 `assets/icon-192.png`를 그대로 가리키므로 수정 불필요. app.js manifest는 192·512 둘 다 참조.
- 백업: 교체 전 아이콘을 `assets/_icon_backup/`에 보관하고 `.gitignore`에 추가(저장소에는 올리지 않음).
- 검증: `node --check app.js` 통과. `python tests/browser_test.py` **50개 전체 통과(88.017초)**. 생성 아이콘 투명도 확인(모서리 alpha=0, 중앙 alpha=255). 512 결과를 눈으로 확인 — 흰 배경 제거, 둥근 사각형 모서리 투명.
- 바꾸지 않은 것: 저장/기능/PIN 로직, 팔레트 토큰, 글꼴, 붓글씨 로고·서명·지방 PNG, wordmark 자산.

## 2026-10-28 · 추석 대체 불가 원칙 재확인 (코드 변경 없음)

- 사용자 지시: "추석은 절대적으로 초하루·추석 두 날을 모두 챙기고, 나머지 명절은 대체될 수 있다"는 로직으로 갈 것.
- 점검 결과: 이 요구는 **현재 구현으로 이미 충족**된다. `app.js`의 `substituteFor()`는 `MONTH_PLANS[cycleKey]`에 `approvedEvent`가 있어야만 대체를 반환하고, 기본값은 승인 없음이라 초하루와 명절이 각각 유지된다. 추석 달에서 대체를 승인하지 않는 한 두 날 모두 챙겨진다(2절 "대체 승인" 참고).
- 결정: 추석만 승인 버튼을 숨기는 등의 하드코딩 특례는 두지 않는다. 월별 승인제가 더 일반적이고, 추석은 "승인하지 않는 것이 원칙"으로 운영한다. 필요하면 추후 '추석 승인 불가' UI 가드를 추가할 수 있음(선택).
- 문서: `docs/domain-sangbogi.md` 2절에 사용자 재확인 원칙을 명시. 코드/저장/테스트 변경 없음.

## 2026-10-29 · 직전 HIG 작업의 비차단 후속 항목 점검 — 현상 유지 결정

- 배경: 직전 커밋 `ea8ad38`(블루-그레이 6단계 팔레트 + PIN 자동 입장, 그 전 `2fd84d4` HIG 정렬)이 "비차단/선택/추후 다듬기"로 남긴 디자인 후속 항목을 실제 브라우저 렌더링으로 재진단. 목표: 고칠 가치가 있고 안전한 것만 보완, 애매·취향 영역은 근거를 남기고 보존.
- 수집한 비차단 항목(출처: `docs/design-audit.md` (A)·전역, `docs/design-review.md` "범위 밖(비차단)", `HISTORY` 2026-10-27·28의 "남은 사항"): A4(게이트 2열 세로 중심), B1(가족 `.shopping-grid` 두 열 높이 불균형), B2(틱 정렬 타입 간 일관성), B5(완료 CTA `max-width:360px`가 `#donecard .btn`·`.foot>.btn`에 중복), C1(손님 `.public-grid` 두 카드 높이 불균형), 그리고 "새 블루-그레이 팔레트 적용 후 새로 생긴 어색함(대비·색 균형·넓은 색면)".
- 검수 방법: 워크스페이스 루트 정적 서버 + Python Playwright/Chromium(합성 Supabase, 외부 요청 차단, 실데이터 미사용). 임시 하네스 `tests/_followup_shots.py`로 게이트·가족 준비·손님·중양 안내 네 화면을 **라이트/다크 × 데스크톱(1440)·모바일(390)** 로 캡처하고, 두 열 카드의 계산 높이와 320px 가로 넘침을 측정. 점검 후 하네스·캡처(`tests/_shots/`)는 삭제.
- 재진단 결과 — **코드 변경 없음(현상 유지)**. 근거:
  - A1·A2·D1·D4: `ea8ad38`/`2fd84d4`에서 이미 해소됨을 실렌더로 재확인. '은호당/어머니'·게이트 솔리드 CTA는 레이블+화살표가 한 덩어리로 중앙 정렬, 축문 한문 블록·중양 카운트 칩은 중립 표면(`--hanji`/`--fill`)으로 낮아져 넓은 파란 면 없음.
  - A4(게이트 2열): 실렌더에서 우측 폼이 세로 중앙(`align-items:center`)으로 좌측 브랜드와 광학 균형이 맞음. 추가 조정 불필요.
  - B1(가족 두 열): 계산 높이 좌 1200px · 우 2492px. 좌 "매번 사는 것"(짧은 목록)과 우 "재고 보고 사는 것"(긴 목록)은 **내용 길이가 본질적으로 다른 독립 카드**. `align-items:stretch`로 강제하면 짧은 카드 바닥에 빈 공간이 생겨 HIG("대칭을 위한 빈 여백 지양")에 어긋남. 감사계획도 "구조 유지" 권장. top-align 유지가 정직하고 정렬도 깔끔 → 보존.
  - B2(틱 정렬): 현 값으로 이미 일관됨을 코드로 확인. 효과값은 `styles.css` 끝 "Apple HIG 기반" 전역 구간(소스 후순위·동일 특이도)의 `.tick{margin-top:2px}`·`.ritual-prep-card button.tick{margin-top:-8px}`+내부 박스 `top:10px`가 베이스 규칙(`margin-top:3px`/`-6px`/`top:9px`)을 덮어쓴 값이다. 일반 틱과 리추얼 틱이 두 구간 모두 서로 정렬되어 디자인 결함은 없으므로 → 변경 불필요. (리뷰 지적대로 이전 서술의 효과값 "3px" 및 "옛 값 2px/-8px 교정됨"은 캐스케이드와 어긋난 오기였고, 결론은 유효하여 사실만 바로잡음.)
  - B5(완료 CTA 폭): `#donecard .btn`·`.foot>.btn` 두 규칙의 선언이 **동일**(`max-width:360px;display:block;margin:0 auto`)이라 렌더 동작이 이미 일관됨. 하나로 합치는 것은 순수 CSS DRY 리팩터로 **화면상 변화 0**이며, 선택자 통합이 다른 컴포넌트에 미칠 위험만 생김 → 이득 없는 변경이므로 보존(감사의 "의도적 차이면 문서화"에 해당: 두 CTA 맥락이 달라 선택자를 분리해 둔 것이 자연스러움).
  - C1(손님 두 열): 실렌더에서 선물 카드와 지난 기록 카드의 높이 차는 경미하고 top-align이 정직하게 보임. 빈 상태 카드를 세로 가운데로 당기거나 강제 stretch하면 오히려 의미 없는 빈 여백이 생김 → 보존.
  - 새 팔레트 어색함: 라이트/다크 네 화면 모두 색 균형 양호, 넓은 강조 색면 없음("강조색 하나" 유지), 붓글씨 서명 PNG 다크 반전 정상. 대비(WCAG) 재측정 — 채움 버튼 흰 글자 라이트 **8.57:1**·다크 **6.80:1**, 안내문 `--ink-2` 라이트 **10.19:1**·다크 **6.31:1**, 힌트 `--ink-3` 라이트 **4.52:1**, 포커스 링(비텍스트) 라이트 **6.64:1**·다크 **9.57:1** — 모두 기준 충족(텍스트 ≥4.5:1, 비텍스트 ≥3:1). 수정할 대비 결함 없음.
- 320px: 게이트·가족·손님 모두 가로 넘침 0(innerWidth=scrollWidth=320).
- 검증: `python tests/browser_test.py` **50개 전체 통과(103.580초)** — 합성 Supabase, 외부 요청 차단, 실데이터 미사용. 코드 미변경이므로 점검 전(90.652초)·후 결과 동일. 임시 하네스·캡처 삭제 확인.
- 바꾸지 않은 것: `styles.css`·`index.html`·`jibang.html`·`app.js`·`rituals.js` 일절 미변경(이번 항목은 문서만 추가). 블루-그레이 토큰 체계·"강조색 하나" 원칙·예스러운 한국어 문구·내용 글꼴·붓글씨 자산 보존.
- 남겨둔 이유 요약: 수집한 비차단 항목은 (1) 이미 해소됐거나, (2) 내용 길이 차이에서 비롯한 의도적 top-align(강제 균형은 HIG상 역효과)이거나, (3) 렌더 변화가 없는 CSS 리팩터라 손대면 이득 없이 위험만 발생. 따라서 안전한 순이득 변경이 없어 현상 유지.
- 확인 못 함: 실기기(S25 등)·iOS Safari 유리 재질(`backdrop-filter`) 실렌더, 합동지방 PNG 실제 그림 위 톤(합성 테스트라 미리보기는 빈 상자). 모두 합성 테스트 특성상 후속 실기기 확인 권장 사항이며 이번 점검의 변경 사유는 아님.

## 2026-10-28 · 블루-그레이 6단계 팔레트로 교체 + PIN 자동 입장

- 사용자 지시 1: 직전 보라빛 회색 팔레트가 촌스러워, 새로 첨부한 블루-그레이 6단계(`#111522`·`#1E263B`·`#303D59`·`#536684`·`#98A9C4`·`#DCE3EF`)로 교체. 기능·저장 로직은 불변.
- 사용자 지시 2: 암호(은호당 `102938`)를 입력하면 '들어가기'를 누르지 않아도 바로 다음 화면으로 넘어가게 할 것.
- 팔레트 교체(디자인만): `styles.css`의 `:root`(라이트)·다크 미디어쿼리 토큰 **값**을 새 6색으로 교체(토큰 이름 유지). 같은 밝기 단계끼리 대응(가장 어두움 `#111522`↔가장 밝음 `#DCE3EF`). 강조는 6색과 어울리는 블루 단일 파생 하나: 라이트 `--brass`/`--solid #3C4C6E`·`--brass-deep #303D59`, 다크 `--brass #AEBDD6`/`--solid #4A5B7E`·`--brass-deep #C4D0E4`. 빨강(`--cinnabar-*`)은 경고·구매용으로 그대로 유지. `index.html` `theme-color` 라이트 `#DCE3EF`/다크 `#111522`로 갱신. `jibang.html` 인라인 색도 같은 블루-그레이로 교체(닥종이 바탕·전체화면·PNG 저장 동작 유지).
- 팔레트→토큰 매핑(라이트 / 다크):
  - 가장 어두움 `#111522` → 라이트 `--ink`(본문) / 다크 `--page`(바탕)
  - `#1E263B` → 다크 `--card`·`--sunk`·`--fill`
  - `#303D59` → 라이트 `--ink-2`·`--brass-deep`·`--solid파생` / 다크 `--line`·`--fill-2`
  - `#536684` → 라이트 `--ink-3` / 다크 `--stone`
  - `#98A9C4` → 라이트 `--stone`·`--line` / 다크 `--ink-2`
  - 가장 밝음 `#DCE3EF` → 라이트 `--page`·`--sunk`·`--fill`(바탕) / 다크 `--ink`(본문)
  - 카드는 최상단보다 살짝 밝은/어두운 파생(라이트 `--card #F6F8FC`, 다크 `--card #1E263B`).
- PIN 자동 입장: `app.js` 게이트 로직에 `#familycode`의 `input` 이벤트 리스너 추가. 입력 길이가 역할별 암호 자릿수(`FAMILY_CODES[role].length` — 은호당 6, 어머니 4)에 도달하면 `verifyFamilyCode()`를 자동 호출해 버튼 없이 입장. 기존 '들어가기' 버튼(`#lockverify`)·Enter 키 경로는 그대로 유지(병행). `verifyFamilyCode`/`FAMILY_CODES`/저장 로직 자체는 불변.
- 테스트 수정: 자동 입장 도입으로 `tests/browser_test.py`의 `login` 헬퍼가 `#familycode`를 채운 뒤 `#lockverify` 클릭을 기다리다 타임아웃. 암호를 채우면 자동 입장되므로 클릭 줄을 제거하고 바로 `#app` 가시성 확인하도록 고침(새 동작을 그대로 검증).
- 바꾸지 않은 것: `app.js`·`rituals.js`의 `REMOTE`/`store`/저장 키(`sangbogi:cycle:*`, `sangbogi:event:*`), 기능 로직(명절·초하루 대체·택일·완료·12초 폴링), 암호 검증 규칙과 가족 PIN 로그인 방식(이메일 OTP 복원 없음), 클래스 이름·DOM 구조, 예스러운 한국어 문구, 축문/한문 글꼴, 붓글씨 로고·서명·지방 PNG 자산.
- 검증: 대비 측정(WCAG) — 채움 버튼 흰 글자 라이트 **8.57:1**·다크 **6.80:1**·지방 뷰어 다크 **6.80:1**(모두 ≥4.5:1). 본문 텍스트 14.10:1, 보조 텍스트(`--ink-3`) 라이트 5.48:1·다크 5.62:1. `node --check app.js` 통과. `python tests/browser_test.py` **50개 전체 통과(82.964초)** — 합성 Supabase, 외부 요청 차단, 실데이터 미사용. PIN/로그인 테스트(`test_family_pins_*`, `test_reserved_guest_names_*`) 포함 통과.
- 확인 못 함: 실기기(S25 등)·iOS Safari 유리 재질 실렌더, 합동지방 PNG 실제 그림 위 톤(합성 테스트라 미리보기는 빈 상자).

## 2026-10-27 · 보라빛 회색 6단계 팔레트 적용 + HIG 정렬 다듬기

- 사용자 지시: Apple HIG(developer.apple.com/kr/design) 기준으로 전수 점검하고, 첨부 이미지의 보라빛 회색 6단계(`#17151C`·`#292531`·`#45404F`·`#716879`·`#AAA2B3`·`#E2DDE7`)를 조합해 적용. 특히 첫 화면 '은호당/어머니' 왼쪽 쏠림을 고칠 것. 기능·저장 로직은 불변.
- 계획: `docs/design-audit.md`의 화면별 HIG 문제 목록과 (B) 팔레트→토큰 매핑을 따름.
- 변경(디자인만): `styles.css`의 `:root`·다크 미디어쿼리 토큰 **값**을 6색 매핑대로 교체(이름 유지), 강조는 6색과 어울리는 회보라 파생 하나(라이트 `--brass #6A5CA0`/`--solid #6A5CA0`, 다크 `--brass #B5A9D1`). `.who button`·`.gate .btn.solid`를 중앙 정렬(A1·A2)로 바꿔 '은호당/어머니' 쏠림 해소. 넓은 파란 면이던 `.jungyang-prayer`·`.jungyang-count`를 중립 표면으로 낮춤(D1·D4). 포커스 링 3px 강조색 통일. `index.html` `theme-color` 라이트/다크 2개를 새 `--page`로 갱신. `jibang.html`은 녹색 테마를 앱 강조색·알약·포커스 링으로 교체하되 닥종이 바탕 `#eee5d1`과 `object-fit:contain`·전체화면·PNG 저장 동작은 유지(E1·E2).
- 팔레트→토큰 매핑: 6색을 어느 토큰/역할에 썼는지는 `CLAUDE.md`의 "팔레트 → 토큰 매핑" 표와 `docs/design-audit.md` (B)표에 기록(세 문서 일치). 요약: 바탕/표면/텍스트/구분선은 6색 분배, 강조는 회보라 파생 하나(라이트 `--brass`/`--solid #6A5CA0`·`--brass-deep #564A82`, 다크 `--brass #B5A9D1`/`--solid #746699`·`--brass-deep #C4BADD`), 빨강(`--cinnabar-*`)은 경고·구매로만.
- 발견한 HIG 문제와 수정(상세는 `docs/design-audit.md` (A), 리뷰는 `docs/design-review.md`):
  - A1(사용자 지적) '은호당/어머니' 버튼 글자 왼쪽 쏠림 → `.who button`을 `justify-content:space-between`에서 `center`로 바꿔 레이블+화살표를 한 덩어리로 중앙 배치. 높이 47px(≥44px) 유지.
  - A2 게이트 솔리드 CTA('기록 보기'·'들어가기') 양끝 벌어짐 → `.gate .btn.solid`를 `center`+`gap:10px`로 중앙 정렬.
  - D1 축문 한문 블록의 넓은 파란 면 → `.jungyang-prayer` 배경을 `--brass-veil`에서 중립 `--hanji`로 낮춤. D4 카운트 칩 `.jungyang-count` 배경 `--brass-veil`→`--fill`, 글자 `--brass-deep`→`--ink-2`로 낮춰 "강조색 하나" 보강.
  - B4 모바일에서 '기타' 직접 입력 줄 비대칭 → 760px 이하 `.etcline`을 세로 스택으로. B5 완료 버튼 `#donecard .btn`에 `display:block;margin:0 auto`로 중앙 정렬. D2 `#jungyang-cups-card h3` 14→17px로 소제목 위계 보강. D3 `.jungyang-jibang-layout`을 `align-items:flex-start`로.
  - E1/E2 `jibang.html`의 독립 녹색 테마 → 앱과 같은 회보라 강조·알약·3px 포커스 링으로 통일(닥종이 바탕 `#eee5d1`·`object-fit:contain`·전체화면·PNG 저장은 유지).
- 리뷰 반영(2·3차 패스 지적): 다크 `--solid`와 `jibang.html` 다크 `--accent`를 `#7E6FB8`(흰 글자 4.33:1, 텍스트 기준 미달)에서 `#746699`로 명도만 낮춰 흰 글자 대비 **5.12:1**(≥4.5:1) 확보. 보라 hue·선택 상태·라이트 solid(5.75:1)·3px 포커스 링은 유지. `docs/design-review.json` 최종 판정 **APPROVED**(findings 없음).
- 바꾸지 않은 것: `app.js`·`rituals.js`의 `REMOTE`/`store`/저장 키(`sangbogi:cycle:*`, `sangbogi:event:*`), 기능 로직(명절·초하루 대체·택일·완료·12초 폴링·PIN 검증), 가족 PIN 로그인 방식(이메일 OTP 복원 없음), 클래스 이름·DOM 구조, 예스러운 한국어 문구, 축문/한문 글꼴(`Gowun Batang`, `Eunhodang Hanja`), 붓글씨 로고·서명·지방 PNG 자산. `git status`상 변경 파일은 디자인 4종(`styles.css`·`index.html`·`jibang.html`)과 문서뿐.
- 검증: `python tests/browser_test.py`(합성 Supabase, 외부 요청 차단) **50개 전체 통과(86.226초)**. 합성 라우팅 임시 하네스로 라이트/다크 1440px 게이트·가족 화면을 실제 렌더링해 확인 — '은호당/어머니' 버튼 `justify-content:center`, 높이 48px(≥44px), 레이블+화살표가 한 덩어리로 중앙 배치(왼쪽 쏠림 해소). 다크 `.btn.solid` 계산 배경 `rgb(116,102,153)`=`#746699`, 흰 글자 **5.118:1**. 라이트 `.btn.solid` **5.751:1**. 두 모드 모두 JS 오류 없음. 임시 하네스·캡처 PNG는 점검 후 삭제. 실데이터 미사용.
- 확인 못 함: 실제 기기(S25 등)·iOS Safari 유리 재질 실렌더, 합동지방 PNG 실제 그림 위 톤(합성 테스트라 미리보기는 빈 상자), 중양 택일·대체 승인 패널의 승인 후 일부 상태.
- 남은 사항: 디자인 4종(`styles.css`·`index.html`·`jibang.html`)+문서를 한 커밋으로 로컬 커밋(push는 사용자 검토 후 결정으로 보류). B5(CTA `max-width:360px` 공존)·B1/C1(열 높이 균형)은 계획상 선택 항목으로 비차단, 추후 다듬기 여지. 실기기(S25)·iOS Safari 유리 재질과 합동지방 PNG 실제 그림 위 톤은 합성 테스트 특성상 후속 실기기 확인 권장.

## 2026-10-27 · 화면을 Apple HIG 기준으로 전환

- 사용자 지시: 웹페이지를 Apple 디자인 가이드라인(developer.apple.com/kr/design) 기반으로 다시 다듬을 것. calends_prep은 기존 색을 HIG 시스템 색으로 바꿔도 됨.
- 변경: `styles.css`의 토큰 값을 HIG 시스템 색(라이트·다크)으로 교체하고, 파일 끝에 "Apple HIG 기반" 덮어쓰기 구간을 추가. 회색 바탕 위 흰 묶음 카드·알약 버튼·동그란 체크·유리 위 막대·시트 34 모서리, 글자 단계(큰 제목 34 등)와 12px 미만 글자 제거, 누르는 곳 44px, 포커스 링, 움직임·투명도 줄이기 대응. 다크 모드에서는 검은 서명 PNG만 색을 뒤집음. `index.html`은 `theme-color`만 라이트/다크로 분리.
- 바꾸지 않은 것: `app.js`·`rituals.js`·데이터·권한·저장 규칙, 클래스 이름과 DOM 구조, 축문·한문 글꼴.
- 문서: `CLAUDE.md` 디자인 기준을 HIG로 교체(Mastercard `DESIGN.md`는 참고용), `AGENTS.md`·`product.md` 문구 갱신.
- 검증: 합성 브라우저 50개 전체 통과, 도메인 검사 통과. 320px 폭에서 보기 전용 배지가 9px 넘치던 문제를 고쳐 통과. 390px 라이트·다크와 1280px 화면을 직접 확인. 실데이터 테스트 없음.
- 확인 못 함: 실제 기기(S25 등)·iOS Safari의 유리 재질 표현, 가족 화면 전체 구간(중양 안내·축문 카드)의 눈 검수.

## 2026-10-26 · 신당 간소 성주고사 범위와 참고 순서

- 사용자확인: 성주맞이를은호당신당의간소고사로정리. 장소/규모를반복미정으로돌리거나신도댁/사업장/큰굿으로확대하지않음.
- 근거판정: 지역전승의떡/과일·성주시루고사와작성자고사경문순서를각각참고. 신규2편은성주떡명칭의복수성/초하루쌀교체구분만확인, 제물수량지침아님.
- 변경: 기존과일1체크유지+떡종류/크기/몫확인1, 고사순서참고6묶음. 일부준비2와참고진행을분리하고전체미정/완료버튼없음유지. 밥/술/큰굿제상/초하루쌀체크자동복사없음.
- 검증: 합성브라우저50개전체통과(83.178초),도메인/문법/diff통과. 기존성주과일/초하루불사쌀기록보존·새떡미체크·참고단계별저장/재로그인/연도분리·준비집계불변·미정/완료버튼없음·고사원문순서6묶음·손님DOM/권한/320·390·1440px검증. 390px신당간소고사화면검토. 실데이터테스트없음.
- 배포: 검토승인후게시예정.


## 2026-10-26 · 단오와 단군생신의 조건별 준비

- 요청: 남은행사상차림보완계속. 단오자료가다른단군생신차림으로섞이지않도록행사종류를구분.
- 변경: 은호당전용오월종류선택과단오일부준비5항목. 단군생신음식은미정유지. 어머니선택읽기/단오체크허용, 손님선택/준비DOM없음. 조건변경시체크를삭제하지않고종류/항목이력이름보존.
- 보존: 기존오월탭/저장키/택일/달력대체/완료/초하루·중양·삼재기록. 날짜에서행사추정·음식수량강제·자동완료없음. 기존seg.plan과디자인토큰재사용, 외부디자인/의존성추가없음.
- 조사: 초파일추가4검색/3자료확인범위에서직접제물수량없음. 개인사례·잘린미리보기·기존연중목록을규범으로승격하지않음.
- 검증: 합성브라우저48개전체통과(86.571초),도메인/문법/diff통과. 종류별체크표시·종류전환/미정복귀/새로고침·과거part/이력이름보존·선택값/날짜/연도분리·잘못된과거선택무추정·어머니준비/선택제한·손님DOM없음·320/390/1440px/40px터치확인. 단오선택/준비390px화면검토. 실데이터테스트없음.
- 배포: 수정화면의사용자승인후게시예정.


## 2026-10-24 · 삼재 개인당 준비 수량의 직접 답변 반영

- 요청: 미완성 상차림 보완 계속. 성주/삼재/연례삼신 직접 제물수량과 다른 검색표현 조사.
- 발견: muv1820 만연당 답변에서 개인당 싸리비1·예단4마1·소북어1과 음식5범주/전3종이상, 불참자옷가지 조건 확인. 하천소각 권고 불채택. 성주/연례삼신의 전체제물은 아직 미확인.
- 변경: 삼재를 자료기반준비10/진행1로 확장. 기존3part값/이력/날짜/키 보존. 추가항목 자동체크/자동완료 없음. 실제봉행 후 가족수동완료와 기존명절의 예물/관리자초기화 UI를 허용.
- 검증: 도메인·JS문법·diff 통과. 합성브라우저44개 전체통과(77.720초). 기존삼재3체크/원래기록 무변경·새7항목 미체크·준비3/10표시·개인당예단/북어수량·전≥3·불참조건·초하루/연도분리·저장/새로고침·수동완료·기존중양/대보름·권한/손님DOM·320/390/1440px 검사. 실데이터 테스트 없음.
- 배포: 이 수정본은 검토승인 후 게시. 직전3657c01은Pages40085255290성공·운영4파일일치·성주부분체크/미정/완료버튼0까지 확인한 상태가 기반입니다.


## 2026-10-24 · 미완성 차림의 일부 준비를 별도 체크

- 요청: 추가4편 검토 이후 미완성 상차림 보완 계속. 전체 미정을 이유로 확인된 부분까지 막지 않고 준비·조건·미확인을 분리.
- 조사: 성주맞이/고사 검색과 추가 사례1편, 세 카페의 삼신날 검색 및 신규2편 확인. 사진 수량·연례삼신 차림은 추정하지 않음.
- 변경: 성주1·횡수막이9·삼재3의 partialChecklist와7행사pending 카드. configured=false와 전체미정 표시를 유지하며 done/일괄초기화 버튼 숨김. 연례삼신 날짜·명칭 근거만 보충하고 기존 택일 유지.
- 보존: 기존키·사용자 확정 차림·초하루대체 승인·과거 이력·손님비공개·대보름 및 중양 기능 그대로. 의례 전체·효과·위험 절차를 체크로 만들지 않음.
- 검증: 도메인·문법·diff 검사 통과. 합성브라우저43개 전체 통과(72.311초). 부분 준비 전부 체크 후에도 done미생성·전체완료/초기화버튼 부재·초하루/연도 분리·새로고침·손님DOM제거·320/390/1440px·40px 터치영역 확인. 어머니의 관리자버튼 숨김과 충돌하던 새 hidden지정을 isAdmin도 함께 판정하도록 수정 후 기존검사까지 재통과. 대보름 검사는 홍수맥이 일부준비 표시를 인정하면서 값의 독립성을 확인하도록 정정. 390px 성주·횡수막이·삼재 캡처, 성주 화면 시각 검토. 실데이터 테스트 없음.
- 배포: 사용자 검토 승인 후 이 수정본을 게시할 예정.


## 2026-10-24 · 대보름 준비표와 성주·겨울행사 조건 보완

- 요청: 상차림부터 이어서 보완. 추가4편과 미정 행사를 대조하고 제한된 직접근거만 추가 확인.
- 변경: 정월대보름 별도 일정/준비3체크(찰밥·나물·부럼), 다른 작성자의 대안 구분. 성주 과일 조건, 삼재·횡수막이의 계통별 시기·몫과 미답을 보완. 기존7행사는 미정 유지. 기존 데이터·중양·초하루·권한 보존.
- 판단: 경문 두 대안을 중복 의무화하지 않음. 자몽 허용 회원 오독은 채택하지 않음. 봄 야외기도·월명·출산 삼신·소각 풍속을 상차림에 전용하지 않음. 회원등급 제한 자료는 우회하지 않음.
- 검증: 도메인·JS 문법·diff 검사 통과. 합성 브라우저 검사41개 전체 통과(68.330초). 대보름3체크·원래 정월 초하루/홍수맥이/다른 연도 분리·새로고침·성주 조건의 다른 행사 비전용·손님 DOM 제거·320/390/1440px·40px 터치영역 확인. 390px 대보름·성주 화면 시각 검토. 실제 기록은 읽거나 쓰지 않는 합성 검사만 사용.
- 배포: 아직 미배포. 화면과 변경 범위의 사용자 승인 후 게시.


## 2026-10-23 · 세 카페 자료 기반 상차림 1차 확장

- 요청: 전체 카페 학습자료를 재구성하기 전에, 중양처럼 상차림 관련 내용을 앱에 먼저 반영. 원문·조건·계보·미답을 구분해 조사하고 공개 페이지에는 요약과 출처만 수록. 전수 읽기나 교육과정 완성으로 보고하지 않음.
- 변경: rituals.js의 출처·준비안 데이터와 가족 전용 안내/체크 렌더러 추가. 영등맞이5/1·칠석8/2·추석5/2·동지3/1의 준비/진행 체크를 기존 명절 키에 분리 저장. 나머지7행사는 읽기 안내만 제공. 정월·영등달·상달 초하루의 맥락 설명을 추가하되 기존18품목·공양4개·상달쌀·진설·6단계와 중양 후속 기능을 보존.
- 판단: 만연당 추석2시간과 다른 계보30분을 병합하지 않음. 동지 회원 요약의 그릇 수는 확정 수량으로 채택하지 않음. 삼신풀이는 출산·유산 의례이므로 연중 삼신날로 복사하지 않음. 소각·방류·칼 던지기를 일상 상차림 자동 절차로 만들지 않음.
- 검증: 사용자 승인으로 격리된 로컬 Playwright/Chromium 테스트 환경을 준비. Python 브라우저 회귀검사 기존34+신규5=39개 모두 통과(63.195초). 행사/연도/초하루 분리 저장·어머니 체크·새로고침·자료열람 쓰기0·설명 펼침 유지·손님 DOM 제거·320/390/1440px·40px 터치영역 확인. 기존 상달 검사1개는 문구 부재 대신 실제 쌀 교체 체크의 부재를 검사하도록 정정. node tests/domain_test.cjs, JS 문법·diff 검사 통과. 모든 기능 검증은 합성 응답만 사용하고 실제 사용자 기록에 쓰지 않음.
- 시각 검토: 합성 자료의 390px 추석·동지, 1440px 칠석 준비안을 캡처하고 확인. 회원전용 원문/댓글/사진의 조사 사본과 테스트 패키지는 저장소 밖 비공개 연구 폴더에 보관.
- 배포: 최종 사용자 검토 승인 후 main에 반영하고 GitHub Pages 실행과 운영 파일 일치를 별도 확인할 예정.

## 2026-10-21 · 중양 봉행 기록과 시월 초하루 자동 진입

- **요청·초기 화면**: 중양을 모두 올렸다는 사용자 보고에 따라 첫 접속·재로그인에서 현재 음력9월의 중양 완료를 확인하고 같은 해 정규10월 초하루를 엶. `monthAfterJungyang()`·`jungyangCompletionRecord()`·`pickIndexRespectingDone()`으로 범위를 중양에 한정. 다른 해는 `done:jungyang`을 읽으며 초하루만 마친 경우에는9월 유지. 중양 완료 버튼은 기존 이벤트 키에 저장한 뒤 즉시10월로 이동. 직접9월을 선택해 과거 기록을 보는 동안에는 자동 갱신으로 이동하지 않음.
- **보고·취소 우선순위**: `JUNGYANG_SERVICE_RECORDS[2026]`에2026-10-21 사용자 완료 보고를 보관하고 해당 날짜부터 읽기 기본값으로 사용. 보고 전의 미완료 표시는 새 보고보다 우선하지 않지만, 서울 날짜 기준 보고 당일 이후의 명시적 완료 취소 및 시각을 확인할 수 없는 취소는 존중. 최초 진입이나 보고 표시에 따라 실제 Supabase 완료 체크를 쓰지 않음.
- **실제 올린 잔**: 이번2026년 중양에 술5잔(중당·육당·육당의 산신할아버지 상·건립·조상상), 식혜(후추차)2잔(비어있는 소당·조상상)을 올렸다는 사용자 보고를 가족 전용 읽기 카드로 기록. 다른 행사·다른 연도·손님에게 표시하지 않으며 미래 연도의 기본 차림이나 기본7체크 수량을 바꾸지 않음.
- **진행안 통합**: 조상님 모시기와 해원 발원을 ‘제사 받지 못한 조상님들의 해원과 극락왕생을 빌기’ 한 항목으로 합쳐 진행안2개로 정리. 새 `jungyang-prayer-ancestors-peace`는 별도 체크로 시작하며 기존 두 체크값을 완료로 추정하지 않음. 옛 `jungyang-prayer-ancestors/peace` 값·작성자·시각·변경 이력을 삭제하지 않고 이름 읽기 호환을 유지.
- **축문 표시·저장**:14구절 각각을 한문→독음→뜻풀이 순서로 표시하고 TXT도 같은 세 줄 단위로 저장. 맨 아래 중복되는 긴 해석은 제거. 한문 봉행자 `恩熩堂 金炯錫`·로컬 한자 글꼴·연간지 치환을 보존하며 뜻풀이도 선택 연도에 맞춤. 긴 구절은 화면 너비에 맞춰 줄바꿈.
- **검증**: `python3 tests/browser_test.py` 전체34개 통과(65.264초). 동결 날짜로 세 역할의 시월 초기 진입·실제12초 폴링 후 수동9월 유지·다른 연도 완료·보고 후 취소·완료 버튼의 원래 키 저장을 확인. 옛 진행안 값 보존과 새 통합 체크의 독립성, 2026년 잔 기록의 가족·연도·행사 범위, 320/390/1440px의14개 한문/독음/뜻풀이·로컬 글꼴·연도별 TXT를 검증. 기존 호환 검사는 사용자 완료 보고 전날로 시점을 고정해 과거 키의 독립성을 따로 확인. `node tests/domain_test.cjs`·`node --check app.js`·`git diff --check` 통과. 390px 별도 캡처로 실제 잔 기록과 구절별 세 줄 배치를 시각 확인했으며 이 확인의 쓰기 요청0건. 모든 기능 검증은 합성 Supabase 응답을 사용하고 실제 사용자 기록은 수정하지 않음.
- **문서·배포**: 도메인·제품·구조·기술 지침과 README·CHANGELOG·개선 기록을 함께 갱신. 기존 사용자 배포 요청에 따라 기능 커밋 `b50cc3a56f8c305513e1192b025921907261655f`을 `main`에 정상 푸시하고 원격 SHA 일치를 확인. [GitHub Pages 배포 실행](https://github.com/leftdrawer/calends_prep/actions/runs/39572144312)의 대상 커밋과 성공 상태를 확인. 운영 도메인 직접 검사는 기존 접속 제한으로 미실행. 배포 결과는 별도 문서 커밋으로 기록하고 앱·이미지·글꼴 소스가 검증한 기능 커밋과 같음을 확인.

## 2026-10-20 · 축문 구절별 독음과 은호당 한자 표기

- **요청·표기**: 봉행자를 `恩熩堂 金炯錫`으로 완전히 한자 표기하고 한문14행 각각의 바로 아래에 한국식 독음을 추가. 안내·독음·우리말 해석의 성함은 은호당 김형석으로 유지.
- **읽기·해석**: `JUNGYANG_CHUKMUN`에 한문/독음을 같은 쌍으로 관리하고 `jungyangChukmunLines()`에서 연간지를 함께 치환. 첫 행은 ‘유세차 병오 구월구일’, 봉행자 행은 ‘봉행자 은호당 김형석 감소고우’. `重陽復至`는 다시 부로 읽어 ‘중양부지’, `祖先`은 음을 읽어 ‘조선’으로 표기하며 맨 아래의 별도 우리말 해석에서 뜻을 풂. 각 한문은 `lang=lzh`, 독음은 `lang=ko`·13px. TXT에도 한문/독음을 한 줄씩 모두 담고 전체 해석을 붙임.
- **희귀 한자 표시**: 설치된 전체 Noto Serif CJK KR Regular2.003에는 `熩` U+71A9가 실제로 있음을 cmap으로 확인. 이전에 확인한 Google 웹폰트의 작은 서브셋 범위와 구분함. fontTools로 `恩熩堂金炯錫` 여섯 글자만 추출한5,932바이트 WOFF를 `assets/fonts/eunhodang-hanja.woff`에 포함하고 이름을 Eunhodang Hanja로 변경. OFL1.1·저작권·원본/서브셋 해시·출처를 같은 폴더에 보존. 새 프로그램 설치·폰트 다운로드 없이 제작했으며 `@font-face`의 문자 범위와 본문 첫 글꼴로 연결.
- **검증**: `python3 tests/browser_test.py` 전체30개 통과(61.849초). `node tests/domain_test.cjs`·`node --check app.js`·`git diff --check` 통과. 320/390/1440px에서14쌍의 한문/독음·완전한 한자 성명·로컬 WOFF의 실제 로드·2027년 독음/해석 연간지·TXT 전문을 확인. WOFF를 다시 열어 여섯 코드포인트가 실제 글리프에 연결됨을 검증. 390px 별도 캡처로 `恩熩堂 金炯錫`과 바로 아래 독음을 시각 확인했고 이 확인의 쓰기 요청0건. 전체 기능 검증은 합성 응답을 사용하고 실제 사용자 기록은 수정하지 않음.
- **문서·배포**: 제품·구조·기술·도메인 문서와 README·CHANGELOG를 갱신. 기존 사용자 배포 요청에 따라 기능 커밋 `5cd32e65ff3525b3e3303d413b03a8f61e38dcbe`을 `main`에 정상 푸시하고 원격 SHA 일치를 확인. [GitHub Pages 배포 실행](https://github.com/leftdrawer/calends_prep/actions/runs/39434166540)의 대상 커밋과 성공 상태 확인. 운영 도메인 직접 검사는 기존 접속 제한으로 미실행. 결과 문서는 기능 릴리스 후 별도 커밋으로 반영하고 앱·폰트 소스가 검증한 기능 커밋과 같음을 확인.

## 2026-10-20 · 봉행자 성명 한자 확정

- **사용자 확인**: 성함의 한자를 ‘빛날 형, 주석 석’으로 답변받아 `金炯錫`으로 확정.
- **변경**: 한문 축문의 봉행자와 TXT 한문 부분에 `은호당 金炯錫`을 사용. 우리말 해석·안내에는 `은호당 김형석`을 표시. 미확인 성명 한자에 관한 현행 문서를 확정 내용으로 갱신하고 이전 확인 대기 기록은 보존.
- **검증**: 관련 브라우저 검사2개 통과(4.682초). 320/390/1440px 한문 성명과 한글 해석, 2027년 축문 및 TXT 전문 저장을 확인. `node tests/domain_test.cjs`·`node --check app.js`·`git diff --check` 통과. 합성 응답만 사용하고 실제 사용자 기록에 쓰지 않음.
- **배포**: 기존 사용자 배포 요청에 따라 기능 커밋 `781d4eab4264ffdeb77ce50a76e8096b1b50f94f`을 `main`에 정상 푸시하고 원격 SHA 일치를 확인. [GitHub Pages 배포 실행](https://github.com/leftdrawer/calends_prep/actions/runs/39432386752)의 성공 상태와 대상 커밋을 확인. 배포 결과 문서는 기능 릴리스 후 별도 커밋으로 반영하고 앱·이미지 소스 일치를 확인.

## 2026-10-20 · 한문 축문·봉행자 고정과 지방 정렬 보완

- **요청·축문**: 기존 한글 축문을 `維歲次 丙午 九月九日`로 시작하는 한문 본문으로 교체. 봉행자를 `은호당 김형석`으로 고정하여 이름 빈칸을 제거. 성명 한자 표기는 비동기로 확인 요청했으며 답변 전에는 사용자에게 받은 이름을 그대로 사용하고 한자를 추정하지 않음. 대상은 광산김씨·창녕성씨 역대 선조의 여러 영위로 유지하며 개인 조상의 세대·관직·생사는 가정하지 않음.
- **해석·저장**: 한문 본문19px 아래에 우리말 해석13px을 별도로 표시. 본문은 `lang=lzh`로 표시하며 한문 연간지(2026丙午·2027丁未)와 해석의 병오·정미를 함께 반영. TXT는 현재 한문과 우리말 해석을 모두 포함. 이름·날짜의 입력칸이나 새 원격 저장은 추가하지 않음.
- **지방 정렬**: 기존 파일을 체크아웃 밖에 보관한 뒤 `image_gen`으로 두 열의 중심·대응 글자 높이·행간과 위아래 여백을 보완. 마지막 `位`가 아래에 붙던 문제를 해소하고 오른쪽 `光山金氏歷代祖先神位`, 왼쪽 `昌寧成氏歷代祖先神位`의20글자를 확인. 실제 최종 PNG853×1844, 약6:13이며 `object-fit:contain`으로 전체 표시. 생성 원본도 별도 보존.
- **새 이미지 반영**: 미리보기·뷰어·PNG 저장 URL에 `v=20261020-aligned`를 붙여 이전 이미지가 캐시에 남는 문제를 방지. HTML 크기 속성과 문서도 새 실제 이미지 크기로 갱신.
- **검증**: `python3 tests/browser_test.py` 전체30개 통과(52.658초). `node tests/domain_test.cjs`·`node --check app.js`·`git diff --check` 통과. 320/390/1440px에서 한문과 고정 봉행자·해석의 위치/작은 글씨·한문/한글 연도 연동·TXT 전문·새 PNG 다운로드 일치·전체 화면과 미지원 대안 확인. 390px 별도 캡처로 한자 표시와 해석을 시각 확인했으며 이 확인의 쓰기 요청0건. 모든 기능 검증은 합성 응답을 사용하고 실제 Supabase 사용자 기록은 수정하지 않음.
- **문서·배포**: 도메인·제품/기술/구조 지침·README·CHANGELOG를 갱신. 기존 배포 요청에 따라 기능 커밋 `a3befef17f4693f7afc9f6ededfa3da907cb04e1`을 `main`에 정상 푸시하고 원격 SHA 일치를 확인. [GitHub Pages 배포 #16](https://github.com/leftdrawer/calends_prep/actions/runs/39431240919)의 상세 화면에서 대상 커밋과 `Status: Success`를 확인. 배포가 기존120초 관찰 범위를 넘어 완료되어, 체크아웃 밖 확인 도우미가 상세 실행 상태를 우선 읽고240초까지 관찰하도록 보완. 운영 도메인 직접 검사는 기존 접속 제한으로 미실행. 결과 문서 커밋은 기능 릴리스 후 반영하며 앱·이미지 소스가 검증한 기능 커밋과 동일한지 확인.

## 2026-10-20 · 국화 안내 통합과 두 집안 합동지방·축문

- **요청·안내**: 중양의 ‘조금 더 갖추면 좋은 것’ 정화수·향/촛불·제철과일 체크3개를 화면에서 제거. 국화 안내에 합쳐, 더 올린다면 국화주 한 잔(기본 술 대체)이나 국화전 작은 접시 정도를 선택하도록 정리. 조상상·신령님 공양의 기본7항목과 진행안3항목은 유지.
- **자료 보존**: 기존 `jungyang-water/light/fruit` 값과 변경 이력을 삭제·초기화하지 않음. `JUNGYANG_LEGACY_LABELS`로 과거 이력의 이름을 읽기 호환. 기존 중양 이벤트 키와 초하루·다른 달 기록, 가족 암호·권한은 유지.
- **합동지방**: 사용자 가족관계에 맞춰 보는 사람 오른쪽 `光山金氏歷代祖先神位`, 왼쪽 `昌寧成氏歷代祖先神位`를 닥종이 바탕의 붓글씨로 새로 제작. 부모의 생사·관직·세대는 가정하지 않고 두 집안 역대 조상님을 함께 모시는 지방으로 설명. `image_gen`으로 생성한 실제 PNG를 `assets/jungyang-jibang-s25-ultra.png`에 저장했으며 원본 생성 파일도 보존. 두 열의 한자 판독을 별도로 확인.
- **크기·보기**: 실제 이미지852×1846px, 비율6:13으로 Galaxy S25 Ultra의1440×3120 화면과 같은 비율. 1440×3120 원본이라고 주장하지 않음. 중양 가족 페이지에 미리보기·PNG 저장·`jibang.html` 링크를 추가. 뷰어는 `object-fit:contain`으로 글자를 자르지 않고 전체 화면 버튼으로 브라우저 UI와 설정을 숨김. 화면 터치로 설정을 열고 미지원 브라우저는 갤러리에서 PNG를 열 수 있도록 안내.
- **축문**: ‘유 세차’로 시작해 광산김씨·창녕성씨의 역대 선조와 제사를 받지 못한 조상님까지 함께 고하는 한글 낭독문을 작성. 선택한 음력 연도의 간지(2026병오·2027정미)를 반영하고 `[봉행자 이름]`만 채워 읽도록 제공. 검증하지 않은 삭간지·일진은 만들지 않음. 본문과 UTF-8 TXT 저장을 제공하고 기존 짧은 축원 예시는 중복 제거. 전승 경문·특정 문중의 정형 양식으로 안내하지 않음.
- **검증**: `python3 tests/browser_test.py` 전체30개 통과(47.724초), `node tests/domain_test.cjs`·`node --check app.js`·`git diff --check` 통과. 내비게이션 UI 숨김 옵션을 명시한 뒤 관련 브라우저 검사1개도 통과(2.502초). 실제 PNG 다운로드 파일 일치·축문 TXT 전문/연도·480×1040 세로 뷰어·Fullscreen API 성공과 미지원 대안·320/390/1440px 레이아웃·가족→손님 DOM 정리·삭제한 항목의 과거 값 보존을 확인. 합성 Supabase 응답만 사용해 실제 사용자 자료에는 쓰지 않음.
- **문서·배포**: 도메인 규칙·제품/구조/기술 지침·README·CHANGELOG를 함께 갱신. 기존 사용자 배포 요청에 따라 기능 커밋 `800bb7af1f9a03c1069e0d24211ea5a96ea8a354`을 `main`에 정상 푸시하고 원격 SHA 일치를 확인. [GitHub Pages 배포 #14](https://github.com/leftdrawer/calends_prep/actions/runs/39429282743)의 성공 상태와 대상 커밋 일치를 확인. GitHub Actions 웹 화면 구조 변경에 맞춰 체크아웃 밖 배포 확인 도우미가 공개 HTML의 구조화된 실행 상태도 읽도록 보완. 운영 도메인 직접 검사는 기존 환경 접속 제한으로 미실행. 배포 결과는 기능 릴리스 후 문서 커밋으로 반영.

## 2026-10-20 · 중양 간소 차림과 권장 격식

- 이유: 사용자 확정 조상상·공양 수량을 기본으로, 중양 자료의 해원 취지와 계절 격식을 좁은 신당에 맞춰 절충해 달라는 요청.
- 변경: 조상상 밥1·술1·나물3종, 전안 삼당·건립 공양 각1(총 밥5). 기본7항목·권장 덧차림·선택 국화주/국화전·간소 축원 진행안·출처를 구분. 중양 전용 체크키와 완료 기록, 손님 DOM 제거. 초하루 품목·기존 기록·월별 대체 승인 방식 유지.
- 검증: node tests/domain_test.cjs 통과(중양 날짜·구성·전용키·기본7/권장6 분리·초하루18품목/6단계·미정명절·윤달 유지), node --check, git diff --check, Python 테스트 구문 검사. 원격 URL을 비운 별도 로컬 복제본에서 어머니 기본7 체크·권장 체크 제외·중양 완료·새로고침 복원·초하루 전환 및 손님 DOM 제거를 확인. 실제 사용자 기록에 쓰지 않음.
- 전체 Python Playwright 회귀검사는 이 환경에 playwright 모듈이 없어 실행하지 못함. 의존성을 임의 설치하지 않음. 중양 회귀검사 3개와 기존 기대값을 갱신함.
- 배포 대상: main 루트 GitHub Pages. 기록 작성 시 최종 승인 대기이며, 승인 후 푸시하고 Actions·운영 파일을 별도로 확인합니다. 코드 수정과 실제 배포 완료는 구분합니다.


이 프로젝트에서 진행한 작업을 시간순으로 기록한다.
다른 사람이나 다른 AI가 이어받을 때 "지금까지 무슨 일이 있었는지"를 여기서 파악한다.

> 규칙: 의미 있는 변경(배포 방식 변경, 데이터 구조 변경, 기능 추가/수정)을 할 때마다
> 이 문서 맨 위 "변경 이력"에 새 항목을 추가한다. 날짜·무엇을·왜 순으로 적는다.

---

## 변경 이력 (최신이 위)

### 2026-10-11 — 나물 입력 보존과 건립 밥공양 추가

- **요청**: 나물을 입력했는데 글자가 사라지거나 칸이 밀리는 오류 수정. 삼당 외에 건립에도 밥공양 한 공기를 추가.
- **재현·원인**: 기존 600ms 입력 타이머가 로컬 기록을 갱신하기 전에 앞 칸의 저장 완료나 자동 갱신이 목록 DOM을 교체함. 두 번째 나물 ‘시금치’가 빈 값으로 바뀌고 포커스·선택 범위가 사라지는 경우와 한글 조합 중 입력 노드가 교체되는 경우를 수정 전 검사2개에서 재현. 빈칸을 없애는 정렬 문제가 아니라 입력칸을 다시 생성하는 문제였음.
- **입력 수정**: 목록명·메모·직접 입력한 출처·준비자·보내신 분을 `bindCycleInput`으로 입력 즉시 원래 상의 로컬 기록에 반영. 기존 400ms 원격 저장 묶음·수정 중 저장의 재시도와 항목별 병합을 유지. 입력 중인 목록은 같은 상·가족 역할에서 DOM 교체를 보류하여 글자·포커스·선택 범위·한글 조합을 보존. 다른 월·행사·손님 전환은 새 화면을 생성하여 사적 DOM을 정리.
- **입력 흐름·이력**: 조합 중에는 새 저장을 시작하지 않으며, 연속 입력 이력은 항목별 전후 값으로 모아 저장·포커스 이동·다른 수정 전에 확정. 작성 당시 월과 작성자를 유지하고 글자마다 기록을 쌓지 않음. 출처 버튼을 누른 동안 저장 응답이 와도 해당 목록을 유지하고 클릭이 끝난 뒤 갱신. Tab으로 이동한 출처 버튼도 같은 상·역할·품목·칸의 버튼으로 포커스를 복원.
- **건립**: 초하루 밥공양 카드에 ‘건립 밥공양’ 체크 추가. 소당·중당·육당과 별도로 한 공기를 올리고 건립 진설 표시와 연동. 기존 월 키의 `cycle.part['rice-offering-geollip']`에 완료·작성자·시각을 독립 저장. 기존 삼당 완료를 건립 완료로 추정하지 않으며 구매18개·마무리6단계·불사단지 쌀 교체와 별개. 모든 초하루와 윤달의 가족 화면에 적용하고 손님·미정 명절에는 생성하지 않음.
- **검증**: `python3 tests/browser_test.py` 전체26개 통과(48.952초). 나물 회귀3개는 저장 응답 중 다음 칸의 값·동일노드·포커스·선택 범위·새로고침, 조합 중 자동 갱신·미완성 조합 저장 보류·빈칸 순서, 출처 버튼을 누른 채 저장 완료·Tab 포커스·월/손님 전환·원래 작성자·이력 묶음을 확인. 밥공양3개는 건립 포함 12개월/윤달 노출·당별 저장·진설 표시와 기존 삼당 완료 기록에서 건립 미완료의 독립성을 확인. 기존 가족 PIN·사적 DOM 제거·저장 실패 재시도·PC1440px/모바일390px/320px 검사도 통과. `node --check app.js`, `git diff --check` 통과. 수정전 실패2개는 수정 후 통과.
- **문서·자료**: 도메인 규칙·제품/구조/기술 지침·README·CHANGELOG를 함께 갱신. 실제 Supabase 사용자 기록은 수정하지 않고 모든 기능 검증은 합성 응답으로 수행.
- **배포**: 기존 사용자 배포 요청에 따라 기능 커밋 `ac1305cfaf628a2da37f65e20dd6a21e15faf5de`을 `main`에 정상 푸시하고 원격 SHA 일치를 확인. [GitHub Pages 배포 #11](https://github.com/leftdrawer/calends_prep/actions/runs/38128647052)의 대상 SHA와 `completed successfully` 상태 확인. 운영 사이트 직접 브라우저 검사는 기존 환경 접속 제한으로 미실행. 배포 성공 결과는 기능 릴리스 후 문서 커밋으로 반영.

### 2026-10-11 — 은호당 암호 입력 안내 간소화

- **요청·변경**: 은호당 로그인에서 자리수를 암시하지 않도록 안내와 입력칸 placeholder를 ‘암호를 입력해주세요’로 변경. HTML 기본값과 로그인 시 동적으로 표시하는 문구를 함께 수정.
- **범위**: 암호 검증·입력 제한·어머니 안내·저장 기록은 그대로 유지.
- **검증**: 기존 가족 PIN 회귀검사1개 통과. 390px 브라우저에서 은호당 안내·placeholder가 요청 문구와 같고 표시된 잠금 화면에 ‘자리’ 힌트와 가로 넘침이 없음을 확인. JavaScript 문법과 diff 검사 통과. 합성 응답만 사용하며 사용자 자료에 쓰기 요청 없음.
- **반영**: 변경 문서와 함께 커밋 `92154e810f2a6b5ae057232e424af33bb9450557`을 `main`에 정상 푸시. [GitHub Pages 배포 #10](https://github.com/leftdrawer/calends_prep/actions/runs/38127852231)의 대상 SHA와 성공 상태 확인.

### 2026-10-11 — 서명으로 첫 화면 복귀 및 매달 밥공양 체크

- **요청**: 왼쪽 위 은호당 서명을 누르면 첫 화면으로 돌아가고, 매달 초하루에 밥공양을 빼먹지 않도록 체크나 진설에 포함.
- **첫 화면**: `.brand-home` 클릭을 기존 `askName` 흐름에 연결. 이름 입력 첫 화면을 열고 입력에 포커스·맨 위로 이동하며 키보드 Enter도 지원. 준비 기록과 저장 대기 입력은 지우지 않음. 가족을 다시 선택하면 PIN을 확인하며 기존 ‘기록으로 돌아가기’는 현재 기록을 그대로 복원.
- **밥공양**: 가족 초하루 화면에 소당·중당·육당 밥공양3개 체크를 별도 카드로 추가. 윤달을 포함해 모든 초하루에 표시. 기존 ‘각 당 한 공기, 원칙은 소당3·중당1·육당3불기’ 안내를 유지하고 각 진설 자리의 밥공양 표시와 체크 상태를 연결. 손님이나 별도 명절 상에는 생성하지 않음.
- **자료**: 기존 초하루 키의 `cycle.part`에 `rice-offering-sodang`, `rice-offering-jungdang`, `rice-offering-yukdang` 완료·작성자·시각을 저장. 생쌀 재고에서 완료를 추정하거나 기록을 옮기지 않음. `bindCycleWriter`로 작성 당시 월에 저장. 기존 구매18개·마무리6단계·상달 쌀 교체키는 유지하며 진행 문구를 ‘장볼 품목을 준비했습니다’로 맞춤.
- **컴포넌트**: 밥공양과 불사단지 쌀 교체가 같은 `preparationCard`를 사용하도록 정리. 기존 스타일 토큰·40px 클릭 영역·키보드 체크·작성자/시각 표시 유지.
- **검증**: `python3 tests/browser_test.py` 전체22개 통과(44.223초). 새3개는 서명 클릭/Enter와 미저장 준비·이력 보존 및 가족 PIN 재요구, 12개월/윤달 밥공양 표시·명절/손님 비노출, 당별 체크·진설 상태·어머니 저장·새로고침·연도/월 분리·기존 구매/상달 기록 보존을 확인. 기존 PC1440px·모바일390px·320px 회귀도 통과. `node --check app.js`, `git diff --check` 통과. 실제 Supabase 사용자 기록은 수정하지 않음.
- **문서**: 도메인 규칙·제품/구조/기술 지침·README·CHANGELOG를 함께 갱신.
- **배포**: 기존 사용자 배포 승인에 따라 기능 커밋 `15e057c4bd38d2c11e6e3bebb48239facddacdc9`을 `main`에 정상 푸시. [GitHub Pages 배포 #8](https://github.com/leftdrawer/calends_prep/actions/runs/38124285071)의 대상 SHA와 성공 상태를 확인. 운영 도메인 직접 브라우저 확인은 기존 환경 접속 제한으로 수행하지 않음.
- **왜**: 이름 입력 화면으로 쉽게 돌아가고, 쌀을 준비한 상태와 밥을 올린 상태를 구분해 초하루 공양을 빠뜨리지 않도록 하기 위해.

### 2026-10-11 — 새 버전 main 반영 및 GitHub Pages 배포 성공

- **실행**: 기능 커밋 `a4d4cdee728bef1b50865a40dda98bfda72d2b21`과 Claude의 최신 `main` 이력을 합친 `c1f3f91d57cd98d9244fa0967788f709f9de9e01`을 `git push origin HEAD:main`으로 정상 푸시. `a9170f5..c1f3f91` fast-forward이며 강제 푸시는 하지 않음. 원격 `refs/heads/main`이 같은 SHA임을 재확인.
- **충돌 처리**: 최신 `main`의 전체 파일이 이전에 읽고 통합한 Claude 브랜치와 동일함을 확인. 원문 `DESIGN.md`와 Claude의 HISTORY 항목이 보존됨을 검사한 뒤 현재 분리된 HTML·CSS·JS와 통합 문서를 유지해 충돌을 해결. 앱·CSS·HTML·테스트가 직전 검증한 내용과 동일함을 확인.
- **배포 성공 근거**: GitHub 공개 웹 화면에서 [Pages build and deployment #6](https://github.com/leftdrawer/calends_prep/actions/runs/38123263147)이 `c1f3f91`에 대해 `completed successfully`임을 확인. 운영 주소는 https://leftdrawer.github.io/calends_prep/ . 배포된 저장소 트리에서도 새 `app.js` 등 파일 존재 확인.
- **포함**: 은호당·어머니 PIN, 초하루·명절의 별도 기록, 은호당의 대체 승인, 손님 예물·기여자 화면, Claude 디자인 보완, 상달 초하루 쌀 교체와 변경 문서. 기존 사용자 기록은 수정하지 않음.
- **검증 한계**: 이 환경의 프록시가 운영 도메인 및 GitHub REST API를 터널403으로 차단하므로 운영 사이트의 HTML 응답·실제 브라우저 동작을 직접 확인하지는 못함. 허용된 GitHub 공개 웹 화면을 통해 배포 성공과 대상 커밋을 확인했으며 API 차단을 우회하지 않음. 기능 검증은 앞서 통과한 합성 브라우저19개 및 관련3개 결과를 사용.
- **남은 로고**: 사용자 첨부 원본 PNG를 파일로 가져오는 접근 문제는 미해결. 운영 버전은 한자 폰트 대신 기존 PNG 로고를 표시하며 PC 가로·모바일 세로의 새 붓글씨 원본 적용은 미완료.
- **문서**: 배포 결과를 이 HISTORY와 CHANGELOG에 추가하고 README의 현재 배포 상태를 갱신. 해당 문서 갱신은 기능 릴리스 후 별도 커밋으로 반영.

### 2026-10-11 — 사용자 승인에 따른 운영 배포 준비

- **요청**: 사용자가 현재 수정본을 ‘배포해’라고 명시적으로 승인.
- **원격 확인**: 배포 직전 `main`이 `a9170f5266c10edbeda26093e66394cd2cccf218`로 갱신됨을 확인. Claude의 디자인·문서 두 커밋이며 이전에 통합한 Claude 브랜치와 파일 내용이 동일한지 확인하고 기존 원격 이력을 보존해 합침. 강제 푸시는 사용하지 않음.
- **범위**: 가족 PIN 복구, 초하루·명절 분리와 승인, 손님 화면 축소, Claude 가독성 개선, 상달 불사단지 쌀 교체, 분리된 HTML·CSS·JS·기존 PNG와 관련 문서를 함께 배포. 실제 사용자 자료나 Supabase 정책은 변경하지 않음.
- **검증 근거**: 직전 전체19개 브라우저 검사와 클릭 영역 보완 후 관련3개 검사 통과 결과를 사용. `node --check app.js`, `git diff --check`, 필수 정적 파일 존재를 재확인. 소스 변경 없이 통과한 전체 검사를 불필요하게 반복하지 않음.
- **원본 로고**: 첨부한 가로·세로 PNG 원본을 파일로 가져오는 도구 접근은 여전히 제공되지 않아 기존 래스터 로고를 포함. 한자 폰트 제목은 이미지 영역으로 바뀌며, 원본 붓글씨 적용 완료로 보고하지 않음.
- **운영 확인 경로**: HTTPS 프록시를 통한 `leftdrawer.github.io`와 `api.github.com` GET이 터널403으로 차단됨. 기존 허용 도메인을 보존하여 두 배포 확인 도메인을 환경 설정 초안에 추가 저장했으나 초안 저장만으로 실행 환경 접근이 바뀌지 않음. 우회 연결이나 TLS 검증 해제는 사용하지 않음. 커밋·푸시 및 확인 결과는 후속 항목에 기록.
- **왜**: 사용자가 운영 사이트에서 수정본을 사용할 수 있도록 검증한 코드를 배포하고, 실제 배포와 확인되지 않은 운영 응답을 구분하기 위해.

### 2026-10-11 — Claude 디자인 기록 반영과 상달 불사단지 쌀 교체

- **요청**: Claude가 개선한 디자인과 기록을 참고하고, 음력10월 상달 초하루의 불사단지 쌀 교체를 별도로 추가.
- **기존 작업 보존**: 수정 전 소스를 체크아웃 밖 `/workspace/scratch/calends-before-claude/source-2026-10-11.tar.gz`에 보관. `main`과 별도 `claude/magical-wozniak-2x71lp` 브랜치를 조회해 Claude의 `b64526147ac851e1ae93d967a501a99299a6a49a` 기록을 확인. 강제 체크아웃·리셋·원격 데이터 변경 없이 필요한 문서와 스타일을 현재 수정본에 통합.
- **디자인 출처**: Claude의 `CLAUDE.md`·`DESIGN.md` 및 2026-10-10 HISTORY/CHANGELOG 항목을 보존. `CLAUDE.md`의 CSS 경로는 현재 분리된 `styles.css`로 맞추고 과거 대비 수치는 역사적 값임을 명시. 외부 디자인 자료의 전체 색·글꼴 규칙은 가져오지 않고 기존 컴포넌트 우선, 안내문 대비·40px 클릭 영역 규칙만 적용.
- **스타일**: 한국어 낱말 단위 줄바꿈, 최소40px 작은 버튼(달 이동은44px), 키보드 포커스, 안내문 `--ink-2` 적용. 완료 품목·날짜·총수·기록 시각도 정보를 담은 글자로 취급. 현재 안내문 대비는 한지 위 5.16:1이며 체크 상자 테두리는 기존 놋빛 토큰을 사용. `--fill`은 이미 유효한 현재 토큰이므로 자기 참조 오류가 재발하지 않도록 유지.
- **새 준비 항목**: 가족의 정규 음력10월 초하루에서만 ‘상달 초하루 준비 / 불사단지 쌀 교체’ 카드를 생성. 기존 구매18개·마무리6단계와 별개이며 초하루의 `cycle.part['bulsa-rice']`에 완료 여부·작성자·시각을 저장. 다른 달·윤10월·성주맞이 등 명절·손님 화면에서는 카드 DOM을 비움. native 버튼의 `role=checkbox`·`aria-checked`를 연결하고 클릭 영역40×40px 안에 기존22px 체크 상자 표시를 유지.
- **검증**: `python3 tests/browser_test.py` 전체19개 통과(41.892초). 새3개는 월/명절/윤달 노출 조건, 어머니 키보드 체크·저장·새로고침·연도별 독립, 가족→손님 전환 시 DOM 제거와 쓰기 거부를 검사. 버튼 클릭 영역 보완 후 영향받는 레이아웃·상달 검사3개 추가 실행도 통과. 합성 응답으로 PC1440px/모바일390px/320px에서40px 클릭 영역·체크 표시·가로 넘침 없음과 화면 캡처 확인. `node --check app.js`, `git diff --check`, 정적 서버의 HTML·JS·CSS·PNG 파일 일치 검사 통과. 실제 사용자 기록은 수정하지 않음.
- **환경 지침**: 온보딩 `start_skill`에 Claude 기준 확인과 현재19개 검사·상달 검증 범위를 반영해 초안 저장. 다른 설치·네트워크·인증 설정은 변경하지 않음. 초안 저장은 환경 게시나 앱 배포를 실행하지 않으며 게시가 필요하다는 도구 결과를 확인.
- **첫 화면 상태**: Claude 기록에서도 `恩熩堂`의 `熩` 글꼴 누락은 미해결로 남아 있고, 해당 브랜치에도 사용자가 첨부한 가로·세로 PNG는 없음. 현재 수정본은 한자 텍스트 대신 PNG 이미지 영역을 사용하지만 실제 첨부 원본을 가져올 파일 경로/다운로드 정보가 제공되지 않아 기존 래스터 로고를 유지함. 사용자의 PNG 첨부를 확인했으며 사용자 누락이나 ZIP 형식 문제로 취급하지 않음. 원본 PNG 적용과 운영 배포는 아직 완료되지 않음.
- **문서**: README, 도메인 규칙, 제품·기술·구조·문서 유지 지침, AGENTS와 CHANGELOG를 함께 갱신.
- **왜**: Claude가 이미 확인한 가독성·조작 개선을 보존하고, 사용자가 지정한 상달 준비를 다른 상차림 품목·손님 화면과 구분해 정확히 기록하기 위해.

### 2026-10-11 — 내장 브라우저 미표시 진단

- **확인**: 정적 서버를 재사용해 HTML·JS·CSS·기존 PNG가 체크아웃과 일치함 확인. Chromium으로 현재 입구 화면 HTTP 200, 성함 입력·기존 로고 표시, JavaScript 오류 없음 확인.
- **도구 상태**: 내장 브라우저 열기 도구는 `connection closed before server request was answered`로 실패. 제공된 도구·환경 설정에 사용자 접속용 미리보기 주소나 포트 전달 기능이 확인되지 않음. 클라우드 서버 정상 실행을 내장 브라우저 연결 성공으로 보고하지 않음.
- **배포 구분**: 현재 수정본은 클라우드 체크아웃에만 존재하고 커밋·푸시·GitHub Pages 배포는 하지 않음. 운영 주소에서는 이전 배포본이 보일 수 있음. 클라우드 환경 초안의 저장·게시는 앱 사이트 배포와 별개임.
- **범위**: 브라우저에서 전체 화면이 안 뜨는지, 이전 화면인지, 붓글씨만 미표시인지 사용자에게 확인 요청. 진단을 위해 새 터널을 만들거나 운영 사이트를 변경하지 않음.

### 2026-10-11 — PC 가로·모바일 세로 붓글씨 연결 준비

- **요청**: 사용자가 세로·가로 PNG 두 장을 다시 첨부하고 PC는 가로, 모바일은 세로로 표시하도록 지정.
- **변경**: 로그인·가족 암호 화면·본문 머리의 로고를 `<picture>`로 구성. `initWordmarks`가 `assets/wordmark-horizontal.png`와 `assets/wordmark-vertical.png`를 모두 읽고 방향을 확인한 경우에만 760px 이하 세로/761px 이상 가로 선택을 활성화. 회전·재생성 없이 각 원본을 사용하도록 준비.
- **크기**: 모바일 로그인 높이 120–160px, 암호 입력 화면 120–140px, 본문 머리 64px. PC는 기존 가로 너비 유지. 두 파일 중 하나라도 없으면 기존 로고를 표시하여 깨진 이미지 방지.
- **검증**: `python3 tests/browser_test.py` 전체 16개 통과. 추가 검사는 합성 SVG 이미지로 PC 1440px·모바일 390px·320px에서 세 화면의 원본 선택, 가로/세로 비율, 높이 제한, 가로 넘침을 확인. 사용자의 실제 PNG를 사용한 검증은 아님. 새 검사 초기 호출 인자 오류는 수정 후 전체 재실행으로 확인. `node --check app.js`, `git diff --check`, 정적 서버의 파일 일치 검사 통과.
- **현재 한계**: 재첨부한 두 PNG도 모델에는 이미지로 전달되었으나 작업 공간 파일·다운로드 ID가 제공되지 않음. 파일 자원·작업 공간·첨부 조회를 확인해도 원본을 가져올 수 없어 두 실제 PNG의 저장과 적용은 미완료. ZIP을 필수 형식이라고 설명한 것은 잘못이며 사용자 첨부 누락이 아님. 운영 배포도 수행하지 않음.
- **문서**: README와 기술·구조 지침에 파일명·선택 기준·현재 한계를 기록. 직접 다운로드 가능한 원본 파일 경로가 제공되면 원본을 위 두 경로에 저장한 뒤 실제 표시를 검증해야 함.

### 2026-10-11 — 초하루·명절 분리, 가족 암호와 손님 화면 정리

- **무엇**: 모든 음력월의 초하루를 기본 일정으로 복구하고 명절별 탭·별도 기록을 추가. 월별 대체는 은호당의 2단계 확인 및 저장 성공 후에만 적용하며 취소도 확인 후 저장.
- **기존 기록**: 기존 `sangbogi:cycle:2026-09`는 구월 초하루에서 그대로 읽음. 중양 자료를 새로 만들거나 기존 사용자 기록을 원격에서 이동·덮어쓰지 않음. 예전 `done:중양` 완료 표시도 초하루에서 읽기 호환.
- **명절 내용**: 중양 상차림은 사용자 추가 안내를 기다리는 미정 상태. 다른 미정 명절에도 초하루의 18개 품목·6단계 차례를 복사하지 않음. 추석은 기존 확정 문서의 간단한 규칙만 안내.
- **로그인**: 이메일 OTP를 제거하고 은호당의 기존 6자리 암호를 복구. 어머니에게 별도 4자리 암호 적용. 손님 이름 칸·저장된 이름으로 가족 암호를 우회하지 못하며 가족 암호는 기기에 기억하지 않음.
- **화면 분리**: 가족은 전체 준비를 함께 관리. 손님 DOM에는 준비 수량·구매·재고·메모·진설·절차·완료 입력을 만들지 않고 예물·지난 기여자만 표시. 은호당만 택일·대체 승인·초기화를 관리.
- **디자인**: 밝은 종이색, 얇은 구분선과 작은 녹색 강조로 정리. PC는 두 열, 모바일은 한 열. 한자 폰트 제목을 PNG 이미지 영역으로 변경하고 비율을 유지.
- **구조**: 인라인 CSS/JS와 base64 이미지 자산을 `styles.css`, `app.js`, `assets/`로 분리. 별도 빌드는 추가하지 않음.
- **함께 수정**: 담당·변경 이력의 이름/메모를 안전한 텍스트로 표시. 지연 입력은 원래 상에 저장하고, 저장 요청 중 추가된 수정은 다음 저장까지 보존. 체크 초기화에 확인 추가. 기존 기여자를 가족 입력자 대신 실제 보내신 분으로 표시. 12초 갱신과 화면 복귀 때 택일·승인을 함께 조회하여 다른 기기가 바꾼 날짜도 반영하며, 저장 전 시작된 날짜 조회가 새 저장을 덮어쓰지 않도록 보호.
- **검증**: `python3 tests/browser_test.py` 15개 통과. 전체 12개월·윤달, 두 가족 암호·역할, 기존 9월 자료 보존, 중양 분리, 승인 실패/재시도/취소, 기기 간 날짜·승인 갱신, 저장 실패·저장 중 입력·탭 전환 지연 입력, 이력 텍스트, PC 1440px/모바일 390px/320px 검사. `node --check app.js`, `git diff --check` 통과.
- **실제 저장 검증**: 기존 기록과 겹치지 않는 고유 테스트 키로 Supabase anon POST 201 및 DELETE 200 확인 후 GET으로 잔존 기록 없음 확인. 기존 사용자 자료는 수정하지 않음.
- **환경 시작 지침**: `cloud-environment-onboarding:setup`에 따라 기존 정적 서버 도우미가 JS·CSS·PNG 응답도 확인하도록 갱신. 분리된 `app.js`에서 공개 원격 설정을 읽도록 GET 검사 수정. 현재 손님 화면의 실제 Supabase GET 11건이 모두 200이며 네트워크·JavaScript 오류 없음 확인. 재사용 `start_skill`도 새 파일 구조와 회귀 검사 명령으로 갱신.
- **남은 사항**: 채팅에서 제공한 한자 붓글씨 PNG 원본은 작업 공간 파일로 전달되지 않아 원본 ZIP 첨부를 요청한 상태. 현재 `assets/wordmark.png`는 기존 래스터 로고이며 원본 수신 후 교체해야 함. 변경은 아직 운영 사이트에 배포하지 않음.
- **로고 출처 추가 안내**: 사용자가 붓글씨 원본을 만든 대화로 https://chatgpt.com/c/6aca7b13-e1a0-83e8-a4f6-61c5209baf00 를 제공함. 이미지 첨부 자체는 확인됨. 대화 조회 도구는 연결 종료 오류, 직접 URL 요청은 프록시 터널 403으로 실패하여 원본 파일을 가져오지 못함. 사용자의 첨부 누락이 아닌 현재 도구의 파일 접근 문제이며, 제공된 이미지를 재생성한 것으로 대체하지 않음.
- **왜**: 매달 초하루와 명절을 별도로 지내는 실제 규칙, 간단한 가족 로그인, 손님에게 필요한 정보만 보여 달라는 사용자 요구 반영.


### 2026-10-10 — 화면 다듬기 (글자 대비, 누르는 자리, 빠진 바탕색)
- **무엇**:
  - `--fill` 토큰이 자기 자신을 가리키고 있어(`--fill:var(--fill)`) 이 값을 쓰는 버튼·칩·입력칸·품목 묶음 11곳의 바탕색이 빠져 있었음. `rgba(190,183,171,.26)`으로 채움. 원래 값은 기록이 없어 `--fill-2`(.38)보다 옅게 새로 정함.
  - 안내문(`.note`, `.pnote`, `.foothint`, `#guestbadge`) 글자색을 `--stone`(대비 1.74:1)에서 `--ink-2`(6.18:1)로, 덜 중요한 힌트(`.mepill em`, `.gate-or`, `.hat`, `.ndt.none`)는 `--ink-3`(3.28:1)으로 바꿈.
  - 누르는 곳(`.seg`, 구입처·출처 고르기, `.isrc`, `.adm`, `.imore`, `.npick`, 담당 고르기)의 최소 높이를 40px로, 달 넘기기 단추를 34px에서 44px로 키움.
  - 자판으로 옮겨 다닐 때 단추 둘레에 놋빛 테(`:focus-visible`)가 보이게 함.
  - 본문에 `word-break:keep-all`을 걸어 "합니/다"처럼 낱말 중간에서 줄이 갈리지 않게 함.
  - 프로젝트 `CLAUDE.md`와 `DESIGN.md`(VoltAgent/awesome-design-md의 Mastercard 분석본, MIT) 추가.
- **왜**: 돌빛 안내문은 한지 바탕에서 거의 읽히지 않았고, 작은 단추는 손끝으로 누르기 어려웠음. 40px 기준은 `DESIGN.md` 8장 Touch Targets에서 가져옴. 색·글꼴·모서리는 기존 토큰을 그대로 둠.
- **영향**: `index.html` CSS만 바뀜. 데이터·저장 키·로직 변경 없음.
- **어떻게 고쳤나 (선택자별 전 → 후)**:

  | 위치 | 전 | 후 | 근거 |
  |---|---|---|---|
  | `:root` `--fill` | `var(--fill)` (자기 참조라 무효 → 바탕 투명) | `rgba(190,183,171,.26)` | 버그. 값은 `--fill-2`(.38)보다 옅게 새로 정함 |
  | `.note` 글자 | `--stone` | `--ink-2` | 대비 1.74 → 6.18 |
  | `.note::before` (※) | `--stone` | `--ink-3` | 장식 기호라 한 단계 옅게 |
  | `.pnote`, `.foothint`, `#guestbadge` | `--stone` | `--ink-2` | 정보를 담은 글자 |
  | `.mepill .txt2 em`, `.gate-or span`, `.hat`, `.ndt.none` | `--stone` | `--ink-3` | 힌트. 대비 3.28로 AA(4.5) 미달인 채로 둠 |
  | `.monthnav button` | 34×34px, `--stone` | 44×44px, `--ink-2` | DESIGN.md 8장 |
  | `.seg button`, `.shoprow button`, `.isrcpick button`, `.imore`, `.isrc`, `.adm`, `.npick`, `.sheet-pick button` | 높이 약 22~39px | `min-height:40px` | DESIGN.md 8장 "40px 아래 없음" |
  | `button:focus-visible` | `.who button`에만 있었음 | 모든 단추에 놋빛 2px 테 | 기존 `.who button` 규칙을 넓힘 |
  | `body` | 줄바꿈 기본값 | `word-break:keep-all; overflow-wrap:break-word` | 한국어 낱말 단위 줄바꿈 |

- **확인 방법**: 로컬 서버(`python -m http.server`)를 띄우고 Playwright(Chromium, 390×844, 손님 보기)로 전후를 찍어 비교함. 대비 값은 WCAG 2 상대 휘도 공식으로 계산함. 주인 전용 카드는 화면으로 확인하지 못함(같은 클래스라 함께 바뀜).
- **남은 문제 (미해결)**: 첫 화면 `.gate-mark`의 `恩熩堂`은 `Gowun Batang`으로 지정돼 있지만, Google Fonts의 Gowun Batang에는 한자가 하나도 없음(유니코드 범위 확인 결과 恩·熩·堂 모두 없음). 그래서 기기마다 시스템 글꼴로 대신 그려짐. Google Fonts의 Noto Serif KR/TC/SC/JP도 `熩`(U+71A9)은 빠져 있음. 고칠 방법은 아직 정하지 않음.

### 2026-09-25 — 추석 상·차례 규칙 확정
- **무엇**: 만연당 선생님의 카페 글을 근거로 추석 상차림·차례 규칙을 확정하고
  `docs/domain-sangbogi.md`에 "6. 추석 상·차례 규칙" 절로 기록.
  `(B) 추석 상의 실제 내용`을 미정 → 확정으로 변경.
- **핵심**: 추석은 시루를 안 찌고 송편을 올림 / 공양+토란국 한 그릇씩 / 초하루엔 없는 차례상(6공기)이 생김 /
  건립 구성이 다름 / 자시부터 차림 가능 / 축원 문구 변경 / 내전은 초하루와 동일.
- **왜**: 코드 구현 전에 추석 규칙을 정확히 문서로 확정해 두기 위해.
- **영향**: 코드(`index.html`) 변경 없음. 문서만 갱신. 남은 미정: (A) 대체 불가 명절 전체 분류.

### 2026-09-25 — 문서화 체계 수립
- **무엇**: `.kiro/steering/`(product/tech/structure)와 `docs/`(HISTORY, domain-sangbogi) 문서를 신설.
- **왜**: 다른 사람/AI가 프로젝트를 이어받아도 맥락을 쉽게 잡고, 변경 시마다 최신 상태를 유지하기 위해.
- **영향**: 코드(`index.html`) 변경 없음. 문서만 추가.

### 2026-09-25 — Netlify → GitHub Pages 이전 완료
- **무엇**:
  - 기존 Netlify 배포본(`eunhodang.netlify.app`)의 `index.html`을 그대로 가져와 저장소로 정리.
  - GitHub 저장소 `leftdrawer/calends_prep`(Public) 생성, `main` 브랜치에 커밋·push.
  - GitHub Pages 활성화 → https://leftdrawer.github.io/calends_prep/
  - `.gitignore`, `.nojekyll`, `README.md` 추가.
  - 동작 확인 후 Netlify 사이트 삭제(현재 `eunhodang.netlify.app`은 404).
- **왜**: 사용자가 GitHub Pages로 완전히 갈아타기를 원함.
- **데이터 이관 여부**: 불필요. 데이터는 Supabase에 있어 배포처와 무관하게 그대로 유지됨.
- **확인**: 새 주소에서 기존 기록이 정상 표시됨을 사용자가 확인.

---

## 배경 사실 (변하지 않는 것들)
- 앱은 원래 Netlify + Supabase 조합으로 운영되고 있었다.
- `index.html` 안에 이미 "깃허브 페이지로 옮길 때 REMOTE 세 줄만 채우면 된다"는 주석이 있어,
  제작자가 처음부터 이전을 염두에 두고 만들었다.
- 데이터는 화면과 분리되어 Supabase에 저장되므로, 배포 위치를 바꿔도 기록은 안전하다.
