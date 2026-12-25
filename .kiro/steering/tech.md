# 기술 / 배포

## 스택

- 정적 HTML + CSS + 바닐라 JavaScript. 별도 프레임워크나 빌드 과정 없음. React로 다시 쓰지 않습니다.
- 시각 토큰은 `vendor/astryx-theme-stone-0.7.16.css`(Astryx Stone 0.7.16, MIT)입니다. `vendor/astryx-theme-stone-fonts.css`는 패키지 원본 기록이고, 화면은 Figtree·Montserrat만 HTML에서 직접 불러옵니다. 한글 폴백은 Pretendard·Apple SD Gothic Neo·Noto Sans KR입니다.
- `index.html`은 화면, `app.js`는 로직, `styles.css`는 반응형 스타일을 맡습니다.
- `assets/`의 PNG 로고·아이콘·합동지방과 봉행자 한자 WOFF는 정적 파일입니다. 기존 외부 웹폰트도 사용합니다.
- 테스트는 Python Playwright + Chromium을 사용합니다. 실행 명령은 `python3 tests/browser_test.py`입니다.
- 화면 밝기는 기기의 `prefers-color-scheme`을 따릅니다. `index.html`과 `jibang.html`은 로드할 때 `sangbogi:theme`을 지우고 `data-theme`을 쓰지 않습니다. 홈 화면 매니페스트의 바탕색도 같은 미디어 쿼리를 봅니다.
- 화면 회귀는 앱 빌드와 별도로 `@playwright/test` 1.65.1을 씁니다. `npm run test:visual`이 휴대폰(390×844)과 태블릿(834×1112)에서 입구·암호·초하루 준비·손님 예물·합동지방을 기준 이미지와 비교합니다. 기준은 Linux용 Playwright 1.65.1 Chromium에서 만들었고, GitHub Actions `visual` 워크플로가 `ubuntu-latest`에서 같은 버전 Chromium으로 비교합니다. 날짜는 2026-11-16 정오로 고정하고, 밝기는 테스트의 라이트 `colorScheme`입니다. 예전 `sangbogi:theme=dark`를 넣어 두어도 화면은 라이트로 남습니다. 계속 움직이는 효과 레이어는 기준에서 뺍니다. Supabase는 합성 응답만 씁니다.

## 저장과 로그인

- `app.js`의 `REMOTE` 객체가 Supabase 프로젝트와 공개 anon 키, `sangbogi` 테이블을 가리킵니다.
- 우선순위: Supabase → 호스트 `window.storage` → 브라우저 `localStorage`.
- `sangbogi`는 key-value 형태이며 `value`는 JSON 문자열입니다.
- 기존 월 기록 `sangbogi:cycle:<월>`은 초하루 데이터입니다. 명절은 `sangbogi:event:<월>:<id>`, 대체 승인은 `sangbogi:calendar:<월>`로 나눕니다.
- 가족은 Google OAuth로 로그인하고, Supabase의 `sangbogi_access`와 RLS가 원본 읽기·쓰기를 판단합니다. 은호당만 `picked`와 `calendar` 키를 수정할 수 있습니다. 통신 오류로 권한을 확인하지 못하면 로그인을 유지하고 다시 시도하라고 안내합니다. 로그아웃은 `scope:'local'`이라 다른 기기의 접속은 남습니다.
- 손님은 `sangbogi_guest` 공개용 자료만 읽습니다. 원본의 준비·구매·메모·승인·변경 이력은 반환하지 않습니다. 손님에게는 원본 테이블 쓰기 권한이 없습니다.
- 전환은 `supabase/001_prepare_access.sql` → 가족 로그인·새 클라이언트 확인 → `supabase/002_lock_private_records.sql` 순서로 수행했습니다. 002는 2026-12-20에 운영에 실행했고, 그 뒤 공개 키로 원본을 읽거나 고치면 401로 거절됩니다.
- 목록·메모·직접 입력한 출처와 성함은 입력 즉시 해당 상의 로컬 기록에 반영합니다. 저장은 기존 400ms 묶음 처리를 사용하고, 저장 중 추가 수정은 다음 저장까지 유지합니다.
- 입력 중인 목록은 저장 완료·12초 자동 갱신 때 DOM을 교체하지 않습니다. 포커스·선택 범위·한글 조합을 유지하며 포커스 이동 후 갱신합니다. 다른 월/행사나 손님 화면으로 바꾸면 이 보호를 적용하지 않습니다.
- 입력 이력은 저장·포커스 이동·다른 수정 전에 항목별로 묶어 확정합니다. 한글 조합 중에는 새 저장을 시작하지 않으며, 기록은 작성 당시 월과 작성자에 귀속됩니다.
- 상달 초하루의 불사단지 쌀 교체는 기존 `cycle.part['bulsa-rice']`에 `stamp`와 `bindCycleWriter`로 저장합니다. 새 테이블·마이그레이션 없이 초하루 월/연도 키에 귀속됩니다.
- 밥공양은 `cycle.part`의 `rice-offering-sodang`, `rice-offering-jungdang`, `rice-offering-yukdang`, `rice-offering-geollip`에 같은 방식으로 월별 저장합니다. 기존 생쌀·구매 기록에서 완료를 추정하거나 값을 옮기지 않습니다.
- 12초 주기 및 화면 복귀 갱신은 택일과 월별 승인을 함께 읽습니다. 택일 저장 중 조회와 이전 조회 응답은 새 저장을 덮어쓰지 않습니다.

## 실데이터 주의

- 실데이터가 있습니다. 기존 키·값을 초기화하거나 명절 키로 복사하지 마세요.
- 구월 초하루의 기존 자료는 기존 키 그대로 표시합니다. 예전 명절 이름 완료 표시도 초하루에서 읽기 호환합니다.
- 명절 상 내용이 정해지지 않았으면 초하루의 품목과 차례를 자동으로 가져오지 않습니다.
- 테스트는 합성 응답을 사용합니다. 실제 저장 확인이 필요하면 기존 기록과 겹치지 않는 고유 테스트 키만 사용하고 검사 후 정확히 그 키만 삭제합니다.

## 로컬 및 배포

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

GitHub Pages 저장소는 `leftdrawer/calends_prep`, 배포 소스는 `main` 루트입니다.
앱 주소: https://leftdrawer.github.io/calends_prep/
`.nojekyll` 파일로 정적 파일을 그대로 제공합니다. 배포 시 HTML, JS, CSS, assets 모두 포함하세요.
클라우드 실제 브라우저 HTTPS 검사는 NSS 저장소 쓰기 접근을 확인하고 TLS 검증을 유지합니다.

## 중양 전용 준비 (2026-10-21 갱신)

- 중양 기본 준비 7항목·진행안 2개는 기존 명절 키의 `cycle.part`에 `jungyang-*` 이름으로 저장합니다. 새 테이블·실데이터 이관·로그인 변경은 없으며, 기본 7항목만 별도 집계하고 완료는 `done:jungyang`에 기록합니다.
- 제거한 권장 체크 `jungyang-water/light/fruit`와 통합 전 `jungyang-prayer-ancestors/peace`는 저장된 값·작성자·시각을 지우거나 다른 항목으로 옮기지 않습니다. `JUNGYANG_LEGACY_LABELS`로 과거 이력 이름을 유지합니다. 새 통합 체크 `jungyang-prayer-ancestors-peace`는 이전 완료 상태에서 값을 추정하지 않습니다.
- `JUNGYANG_SERVICE_RECORDS[2026]`은 사용자 보고의 완료·보고일(`2026-10-21`)·술과 식혜(후추차) 자리를 담은 읽기 전용 상수입니다. `jungyang-cups-card`는 2026년 가족 중양에서만 만들고 기본 품목·미래 템플릿·DB 체크를 자동으로 바꾸지 않습니다.
- 합동지방은 image_gen으로 제작한 정적 PNG `assets/jungyang-jibang-s25-ultra.png`입니다. 실제 크기는 853×1844, 약 6:13의 세로 비율로 S25 울트라에서 비율을 유지해 표시합니다. PNG·`jibang.html`을 HTML·JS·CSS와 함께 배포합니다. 새 이미지 라이브러리나 외부 런타임 의존성은 없습니다.
- `jibang.html`은 사용자 버튼 동작으로 Fullscreen API를 요청하고 `object-fit:contain`을 유지합니다. 설정 숨기기·다시 열기, 미지원 시 PNG 저장 안내가 있습니다.
- 축문은 `維歲次 丙午 九月九日`과 같이 한문으로 표시하고, 한문 봉행자 `JUNGYANG_CELEBRANT`는 `恩熩堂 金炯錫`으로 고정합니다. 안내·독음·해석은 `은호당 김형석`으로 표시합니다. 선택 음력 연도의 표준 60갑자 연간지를 한문·독음·해석에 연동하며(2026년 丙午/병오, 2027년 丁未/정미), 검증되지 않은 삭간지·일진을 임의로 추가하지 않습니다.
- `JUNGYANG_CHUKMUN`은 한문·한국식 독음·뜻풀이의 14개 묶음과 문단 구분용 `null`의 배열입니다. `jungyangChukmunLines()`가 세 줄의 간지를 함께 치환하며, 각 `lang="lzh"` 한문 행 아래 `lang="ko"` 13px 독음과 작은 구절별 뜻풀이를 표시합니다. 별도의 긴 해석 상수·패널은 제거했습니다. `重陽復至`의 독음은 ‘중양부지’, `祖先`은 ‘조선’이며 뜻풀이의 ‘조상’과 구분합니다.
- TXT도 각 구절을 한문 한 줄·독음 한 줄·뜻풀이 한 줄 순서로 담아 로컬 Blob으로 내려받고 서버에 저장하지 않습니다.
- `pickIndexRespectingDone()`는 첫 진입·재로그인에서만 현재 정규 음력 구월의 중양 완료를 읽고 같은 해 시월 초하루를 고릅니다. 중양 명절 키의 원격 자료와 로컬 수정을 병합하되 해당 키가 저장 대기 중이면 로컬 값을 우선합니다. 구월 초하루만 끝난 상태로는 중양을 건너뛰지 않으며, 수동 월 이동·12초 갱신은 현재 열람 위치를 유지합니다.
- `jungyangCompletionRecord()`는 직접 저장한 `done:jungyang`과 2026년 완료 보고를 판정합니다. 서울 날짜로 보고일 이전에는 보고를 적용하지 않고, 보고일 당일·이후의 명시적 취소는 보고보다 우선합니다. 시각이 없거나 유효하지 않은 직접 기록도 임의로 덮어쓰지 않습니다. 다른 연도는 직접 `done:jungyang` 상태를 사용합니다. 보고를 표시하거나 초기 월을 선택하는 것만으로 원격 기록을 새로 쓰지 않습니다.
- `renderDone()`에서 중양 완료를 새로 켜면 해당 중양 키에 저장 대기 수정을 남기고 시월 초하루로 이동합니다. 완료를 끄는 동작은 이동하지 않습니다.
- 봉행자의 `恩熩堂金炯錫` 여섯 글자는 로컬 `assets/fonts/eunhodang-hanja.woff`로 제공합니다. 환경에 설치된 Noto Serif CJK KR Regular 2.003 한국어 글꼴에서 fontTools로 추출한 5,932바이트 서브셋이며 `熩` U+71A9를 포함합니다. 파생 이름은 **Eunhodang Hanja**, 라이선스는 OFL 1.1이고 `OFL.txt`·`SOURCE.md`를 함께 배포합니다. 제작에 새 패키지 설치·글꼴 다운로드는 없었습니다. 과거 Google 웹폰트 서브셋의 문자 범위를 전체 Noto CJK의 범위와 혼동하지 않습니다.
- `@font-face`의 여섯 글자 `unicode-range`와 한문 본문 첫 글꼴 지정으로 필요한 한자만 로컬 WOFF를 사용합니다. 글꼴의 원본·서브셋 해시와 저작권·제작 정보는 `assets/fonts/SOURCE.md`에 기록합니다.

## 자료 기반 상차림 확장 (2026-10-23)
- rituals.js를 HTML·app.js·styles.css와 함께 배포해야 합니다. 새 서버·테이블·마이그레이션은 없습니다. 새 part 이름은 ritual-행사id-항목id이며 기존 이벤트 키를 그대로 씁니다. 같은 상에서 펼친 자료 설명은 갱신 때 열림 상태를 유지합니다.
- 의존성 없는 도메인 검사와 합성 Supabase를 쓰는 Python Playwright 회귀검사를 유지합니다. 테스트용 브라우저·패키지는 공개 저장소에 포함하지 않습니다.

## 대보름 별도 기록 (2026-10-24)
- 새 daeboreum 일정·정적 준비안은 기존 이벤트 키/part/done 저장 모델을 사용합니다. 이관·초기화·서버 스키마 변경은 없습니다. 기존 HTML/JS/CSS와 rituals.js를 함께 배포하며 외부 의존성 추가는 없습니다.
- CALENDS_PREVIEW_DIR 환경변수로 지정한 로컬 임시 폴더에 새 브라우저 회귀검사의 합성 데이터 검증 화면을 선택적으로 저장합니다. 실데이터는 테스트하지 않습니다.

## 부분 준비 기록 (2026-10-24 후속)
- partialChecklist도 기존 행사part에 저장하며 새로운 테이블·상위 데이터그룹·이관·서버API는 없습니다. 과거 값을 없애지 않습니다. 전체완료/done은 부분 준비의 집계로 생성하지 않습니다. pending은 정적 설명이며 열람으로 쓰기를 만들지 않습니다.

## 삼재 준비안 전환 (2026-10-24)
- 삼재항목은 기존12월이벤트part에 유지됩니다. 신규7항목·진행1은 새part키만 추가하고 기존3항목/예전done을 자동변환하지 않습니다. 새서버/테이블/마이그레이션은 없습니다. 자료준비안 승격은 수동완료/가족예물/관리자초기화 UI를 기존규칙대로 허용할 뿐 자동쓰기·택일변경을 일으키지 않습니다.

## 행사종류 선택저장 (2026-10-26)
- mode['ritual-choice-dano']={state:'dano'|'dangun'|'',by,at}를기존이벤트키에저장합니다. 기존normalise/mergeCycle/logDiff/bindCycleWriter를재사용합니다. 신규서버·테이블·데이터이관은없습니다. 인식못한기존선택값은미정으로보되읽기만으로덮어쓰지않습니다. 새상태에서숨긴part도삭제하지않습니다.

## 성주 참고항목 저장 (2026-10-26)
- 기존seongju이벤트part의ritual-seongju-fruit는그대로입니다. 새cake및step-opening/jowang/seongju/jeonan/gate/closing은독립part에저장하고기존체크에서완료를추정하지않습니다. 서버/테이블/상위그룹변경없음.

## 성주맞이 차림·택일 저장 (2026-11-14)
- 성주맞이 준비10항목은 기존 `sangbogi:event:<연>-<월>:seongju`의 part에 `ritual-seongju-<id>`로 저장하며 새 테이블·이관·서버 변경이 없습니다. 기존 `ritual-seongju-fruit`·`ritual-seongju-cake` 값과 이력은 그대로 읽고 덮어쓰지 않습니다.
- 택일 후보 버튼은 기존 `savePickedDate`를 그대로 사용해 `sangbogi:picked`의 `2026-10|성주맞이 고사`만 바꿉니다. 후보 계산과 카드 렌더링은 읽기만 하며 저장을 만들지 않습니다.
