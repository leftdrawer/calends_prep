# 현재 단계 결과

## 2026-12-20 KST — 초하루·명절 준비 기록 저장 보호

- Codex가 `app.js`에서 저장 직전 조회 실패를 신규 기록으로 오인하는 문제를 수정했다. 다른 달의 저장을 계속하고, 실패한 기록은 같은 탭에서 재조회해 병합한다.
- `tests/browser_test.py`에서 합성 브라우저 61개를 통과했다. 달력·행사 단위 검사와 JavaScript 문법 검사도 통과했다. 자세한 제약은 `docs/domain-sangbogi.md`와 `docs/HISTORY.md`에 있다.
- 저장 보호 커밋 `be6860b`의 원격 푸시를 확인했다. GitHub 검사와 병합 여부는 [PR #16](https://github.com/leftdrawer/calends_prep/pull/16)에서 확인한다. 실제 가족 자료는 시험에 사용하지 않았다. 탭을 닫은 뒤의 미전송 입력 복구와 서버의 동시 쓰기 제어는 이번 범위 밖이다.

---

## 2026-12-20 KST — 운영 접근 전환 적용·검증

- 작업자: Codex / GPT-6. 사용자가 Google OAuth 제공자 자격 증명, 준비 SQL, 두 가족 계정 역할 등록을 적용했다. Codex가 Site/Redirect URL을 확인하고 PR #14를 main에 병합, 배포 뒤 최종 익명 원본 차단 SQL을 실행했다.
- 운영 근거: GitHub Pages 배포 성공, main 기능·화면 CI 성공. Supabase 원본의 anon ALL 정책 제거 확인. 공개 anon 키로 원본 SELECT·PATCH HTTP 401, 손님 자료 SELECT HTTP 200. 차단 후 손님 예물·기여와 본인 Google 로그인·가족 준비 화면을 확인했다. 실데이터는 수정하지 않았다.
- Daybreak 발견 `acf_674f4af0fe3d1c68664f9fd283a172c3` 상태 fixed 확인. 산출: PR #14, `docs/HISTORY.md`, `CHANGELOG.md`, 비공개 인계 `C:\AI Projects\CALENDS-ACCESS-CUTOVER-PRIVATE-2026-12-14.md`.
- 다음 확인: 어머니 Google 로그인과 준비 기록 수정, 본인 저장 동작은 사용 가능한 테스트 기록이 있을 때 검증한다. 운영 익명 원본 접근 차단은 적용됐다. 문서 브랜치 동기화 결과는 새 이력 항목에 기록한다.

---

- 날짜: 2026-12-20 KST
- 작업자: Codex / GPT-6
- 이 단계에서 한 일: Daybreak 발견·초안 PR #14 및 운영 Google 제공자·리디렉션·`sangbogi` RLS 상태를 재확인했다. 어머니 로그인 검증을 기다리느라 익명 접근 차단을 미루지 않도록 인계 문구를 정정했다.
- 산출 파일: `README.md`, `supabase/002_lock_private_records.sql`, `docs/HISTORY.md`, `CHANGELOG.md`, `RESULT.md`; 비공개 인계 문서는 `C:\AI Projects\CALENDS-ACCESS-CUTOVER-PRIVATE-2026-12-14.md`.
- 검증: Google 제공자 DISABLED, 허용 리디렉션 주소 없음, 원본 테이블 `anon` `ALL` 정책을 운영 대시보드에서 확인. SQL 동작은 바꾸지 않았고 실데이터에도 손대지 않았다. 정정 내용은 커밋 `c212b28`로 초안 PR 브랜치에 push했다.
- 다음 단계: 계정 소유자가 Google OAuth 자격 증명과 운영 SQL 준비 단계를 적용한 뒤, 정확한 리디렉션 주소·게스트 자료·본인 로그인을 확인하고 최종 SQL로 익명 원본 접근을 차단한다. 어머니 실제 로그인은 이후 확인한다.
- 막힌 점: 자동 승인 심사가 OAuth·SQL 선행 설정 전의 리디렉션 허용 주소 저장을 거절했다. 주소는 추가되지 않았다. 잠시 바꾼 기본 Site URL은 기존 값으로 복원·재확인했다.

---

- 날짜: 2026-12-14 KST
- 작업자: Codex / GPT-6
- 이 단계에서 한 일: 가족 Google 로그인 및 서버 역할 조회, 손님 전용 자료 경로를 코드에 구현했다. 운영 데이터 전환을 위한 Supabase 1·2단계 SQL을 작성했다. 기존 가족 PIN은 코드에서 제거했다.
- 산출 파일: `index.html`, `app.js`, `supabase/001_prepare_access.sql`, `supabase/002_lock_private_records.sql`, `tests/browser_test.py`, `tests/theme_toggle_test.py`, `tests/visual/`, `README.md`, `AGENTS.md`, `.kiro/steering/tech.md`, `docs/domain-sangbogi.md`, `docs/HISTORY.md`, `CHANGELOG.md`.
- 검증: 합성 브라우저 전체 회귀 58개, 테마 4개, Windows 임시 기준 시각 10개 통과. 첫 Linux CI에서 기존 화면 8개 통과, 새 로그인 화면 2개 차이 발생. CI 실제 이미지를 직접 확인하고 Linux 기준을 갱신한 뒤 후속 CI 10/10 통과. 운영 Supabase에서 원본 테이블의 익명 전체 허용 정책, Google 제공자 비활성화, 테이블 컬럼 구조를 읽기 전용으로 확인했다. SQL은 운영에서 실행하지 않아 RLS 결과는 미검증이다.
- 다음 단계: Google OAuth 제공자·리디렉션 설정, 준비 SQL 실행, 확인된 두 계정 역할 등록, 새 사이트 배포 및 손님·본인 운영 검증 뒤 최종 SQL로 익명 원본 접근 차단. 계정 주소와 역할 등록 SQL은 공개 저장소 밖 `C:\AI Projects\CALENDS-ACCESS-CUTOVER-PRIVATE-2026-12-14.md`에 있다. 어머니 로그인 검증은 나중에 가능하며 익명 차단을 그때까지 미루지 않는다.
- 막힌 점: 운영 Google OAuth 자격 증명이 아직 없다. Supabase SQL Editor 입력은 브라우저 정책 우회로 자동 승인 검토가 거부해 실행하지 않았다. 이 문서 시점에는 운영 데이터 접근 정책과 사이트 배포를 변경하지 않았다.

---

- 날짜: 2026-12-04 KST
- 작업자: Codex
- 한 일: 커서 전용 EunhoFX 연결 제거. 사용자 폰·태블릿 우선 선호를 DESIGN.md에 기록.
- 변경 파일: index.html, tests/browser_test.py, docs/HISTORY.md, CHANGELOG.md, DESIGN.md.
- 검증: 로컬 Chromium 1440/1024/390px 및 일반 모션 PC에서 커서 효과 0, 페이지 오류·가로 넘침 0. 기존 브라우저 검사 57개 중 56개 즉시 통과. 자석 효과가 덮어쓰던 기본 배경 전환 때문에 대비 검사 1개가 중간색을 읽었다. 원본 HTML은 해당 검사 통과했고, 수정본 검사에서 실제 유한 테마 전환의 finished를 기다리도록 보강한 뒤 해당 검사 통과. 전체 57개 재실행은 하지 않음.
- 증거: C:/Users/phlog/Documents/Codex/2026-09-03/goal-read-https-chatcut-io-chatgpt/cursor-effects-verification/ 및 cursor-effects-verification-normal/.
- 다음 단계: 작업 브랜치 변경 검토 후 프로젝트 규칙에 따른 운영 반영. 이번 제거와 별도로 새 시각 효과 적용안은 아직 설계 단계.
- 동기화/막힌 점: 작업 브랜치에서 커밋·push 대상으로 준비. main 병합·운영 배포는 아직 하지 않음. 실제 동기화 결과는 C:/AI Projects/RESULT.md에 기록.

## 운영 반영 승인

- 2026-12-04 사용자 승인 완료. 이 브랜치에서 PR 검사 후 main 병합·기존 배포 경로 적용.
- 최신 배포 상태·실제 응답 검증은 C:/AI Projects/cursor-effects-deployment-2026-12-04.md를 참조. 앞의 승인 대기 상태는 해소됨.
