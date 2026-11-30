# 코드 구조

## 파일

- `index.html`: 로그인과 가족 암호 입력, 달·행사 탭, 가족 준비/공개 예물 영역, 기록판
- `styles.css`: 로그인, PC 두 열·모바일 한 열, 행사 승인, 준비 항목과 기록판 스타일. 색·글자·반경·여백은 Astryx Stone 토큰을 쓰고, 44px·포커스·동작 줄이기는 보조로 둡니다. 원본 Duskdot 스위치는 500×375px 반응형 iframe 뷰포트에서 원래 956×718 좌표계를 약 0.52배로 렌더하고 220×133px 창으로 자릅니다. iframe 바탕만 Stone 페이지색과 맞춥니다.
- `vendor/astryx-theme-stone-0.7.16.css`, `vendor/astryx-theme-stone-fonts.css`, `vendor/astryx-theme-stone-LICENSE.txt`: 고정한 Stone 테마, 패키지 글꼴 기록, MIT 라이선스. 화면은 Figtree·Montserrat를 HTML에서 직접 불러온다.
- `theme-toggle.js`: `previews/duskdot` iframe의 `APP.getState()`를 읽고 Enter 입력으로 앱 화면 밝기에 정렬. 원본 포인터/키보드 조작을 유지하면서 페이지 테마·theme-color·브라우저 저장값을 동기화합니다. WebGL2 미지원 대체 렌더러는 없습니다.
- `previews/duskdot/`: 지정한 원본의 로컬 HTML·모듈·이미지 복사본. 원본 코드는 수정하지 않습니다.
- `tests/theme_toggle_test.py`: 합성 DB 응답으로 원본 WebGL2 로드, 모바일 크롭, 포인터 클릭·끌기, 키보드, 페이지 테마 동기화·저장·새로고침 검사.
- `app.js`: 아래 데이터·일정·저장·화면 로직
- `jibang.html`: 합동지방의 세로 이미지 보기, 전체 화면과 설정 숨기기·PNG 저장. 설정 패널은 Stone 토큰이고 그림 바탕 `#eee5d1`은 유지합니다.
- `assets/`: PNG 로고·기존 홈 아이콘·`jungyang-jibang-s25-ultra.png` 합동지방
- `assets/fonts/`: 봉행자 여섯 한자의 `eunhodang-hanja.woff`, 원본·파생 정보 `SOURCE.md`, 라이선스 `OFL.txt`
- `tests/browser_test.py`: 실제 외부 요청을 차단한 브라우저 회귀 검사. Playwright `BrowserRegression` 외에 Pillow로 아이콘 파일을 직접 검사하는 `AppIconFiles`와 WCAG 대비 헬퍼(`parse_rgb`/`relative_luminance`/`contrast_ratio`)를 포함(아이콘 투명도·팔레트 대비·manifest 회귀 방지)
- `tests/visual/`: `@playwright/test` 화면 회귀. `screens.spec.js`가 입구·암호·초하루·손님·합동지방을 찍고, `baselines/`의 Linux Chromium 기준 이미지와 비교합니다. `playwright.config.js`의 phone(390×844)·tablet(834×1112) 프로젝트가 너비를 나눕니다.
- `docs/HISTORY.md`: 변경 이력
- `docs/domain-sangbogi.md`: 명절·대체·자료 호환 규칙
- `CLAUDE.md`, `DESIGN.md`: 기존 디자인 기준과 외부 참고 자료

## 별도 디자인 미리보기

- `previews/glass-toggle/`: 운영과 독립된 유리 스위치 외관 검토 페이지. SVG/CSS 렌즈이며 WebGL 원본과 구현이 다릅니다. app.js를 로드하지 않고 별도 localStorage 키만 사용합니다.
- `tests/glass_preview_test.py`: 캡처 없이 크기·도안·투명층·조작·저장 격리·모션/투명도 설정 검사.
- 운영 화면은 `previews/duskdot/`의 원본 구현을 iframe으로 표시합니다. Glass 미리보기는 운영 소스가 아닙니다.

## 데이터와 일정

- `HOLIDAYS`: 달별 명절, 고정일/택일/절기와 안정적인 저장 id
- `LUNAR`, `DONGJI`: 기존 음력월 시작일·길이 및 동지 날짜표
- `FIXED`, `VARI`, `GIFTS`, `STEPS`, `TIERS`: 초하루 준비 템플릿
- `eventsFor` / `getSelectedEvent`: 초하루와 그 달 명절 목록·선택
- `cycleKey` / `keyNow`: 기존 초하루 키와 새 명절 키
- `MONTH_PLANS`, `loadMonthPlan`, `saveMonthPlan`: 월별 대체 승인. 저장 성공 후에만 화면 적용. `maySubstituteFirstDay`가 거절하는 행사(`seongju`)는 후보·버튼·저장에서 빠지며, 이미 저장된 그 승인은 `substituteFor`가 무시하고 키는 그대로 둡니다.
- `savePickedDate`: 해당 음력월 범위의 택일, 기존 `sangbogi:picked` 항목 보존
- `completionRecord`: 구형 명절 이름 완료 표시를 기존 초하루에서 읽기 호환
- `monthAfterJungyang`, `jungyangCompletionRecord`, `pickIndexRespectingDone`: 첫 진입·재로그인에서 현재 정규 구월 중양의 완료를 읽어 같은 해 시월 초하루를 선택합니다. 명시적 완료·취소와 2026년 실제 봉행 보고를 함께 판단하며 수동 월 이동·폴링에서는 다시 실행하지 않습니다.

## 저장

- `store`: Supabase / 호스트 스토리지 / localStorage get·set·list
- `LOCAL`, `pending`, `LOCAL_REVISION`, `flush`: 즉시 표시, 원격 항목별 병합, 실패 재시도, 저장 도중 추가된 수정 보존
- `bindCycleWriter`: 체크·출처 등 수정이 작성 당시 상의 키에 저장되도록 연결
- `bindCycleInput`, `CYCLE_INPUTS`, `isEditingList`: 글자를 즉시 로컬 기록에 반영하고, 입력 중인 목록의 DOM·포커스·선택 범위·한글 조합을 저장 완료와 자동 갱신 중에도 유지. 월/행사/손님 전환은 새 화면으로 갱신
- 목록 내부의 포인터 동작이 끝날 때까지 눌린 버튼을 유지하고, Tab으로 이동한 출처 버튼은 같은 상·역할·품목·칸의 버튼으로 포커스를 복원
- `TEXT_HISTORY`, `bufferTextHistory`, `finishTextHistory`: 연속 입력 이력을 항목별로 모아 저장·포커스 이동·다른 수정 전에 확정하여 글자마다 이력이 생기는 것을 방지

## 로그인과 화면

- `initWordmarks`: 가로·세로 PNG 두 파일의 로드와 방향을 확인한 뒤 `<picture>`에 모바일 원본을 연결. 파일 미확보 시 기존 로고 유지

- `FAMILY_CODES`, `showLock`, `verifyFamilyCode`: 가족 PIN 확인
- `isFamily`, `canWrite`: 은호당과 어머니의 준비 권한
- `isAdmin`: 은호당 전용 대체 승인·택일·초기화 권한
- `renderHead`, `renderEventNav`, `renderEventPlan`: 날짜와 행사·대체 상태
- `applyRole`, `render`: 역할/상차림 확정 여부에 따른 노출 및 사적 DOM 정리
- `renderGuestGifts`: 구입처·메모 없이 예물과 보내신 분만 텍스트로 표시
- `loadLog`: 이전 초하루/명절에서 실제 기여자와 예물을 모음
- `renderList`, `renderSang`, `renderSteps`, `renderDone`: 가족 준비 화면
- `RICE_OFFERINGS`, `isFamilyFirstDay`, `renderOfferings`, `offeringPill`: 매달 초하루의 소당·중당·육당·건립 밥공양 체크와 진설 표시
- `preparationCard`: 월별 밥공양·상달 쌀 교체에 사용하는 가족 준비 카드와 접근성 체크 버튼
- `isSangdalFirstDay`, `renderSeasonalPrep`: 정규 음력10월 초하루의 가족 전용 불사단지 쌀 교체 카드. 그 외 화면은 슬롯을 비움
- `BULSA_RICE_ID`: 기존 `cycle.part`에 별도 저장하는 `bulsa-rice` 키. 기존 구매 수량과 차례 단계에는 포함하지 않음
- `renderSheet`: 담당과 변경 이력. 동적 이름·메모는 textContent로 표시
- `askName`: 접속 바꾸기·왼쪽 위 서명에서 이름 입력 첫 화면으로 복귀. 기록과 저장 대기 입력을 보존하고 이름 입력에 포커스

새 명절 품목을 구현할 때 먼저 사용자 규칙을 문서화하고, 그 명절의 별도 저장 키를 사용하세요.

## 중양 전용 준비 (2026-10-21 갱신)

- `isJungyang`, `JUNGYANG_ANCESTOR`, `JUNGYANG_OFFERINGS`, `JUNGYANG_PRAYERS`, `renderJungyang`, `renderJungyangGuide`: 가족 전용 기본 7항목·진행안 2개와 국화 음식 선택 안내. `index.html`의 `jungyang-prep`·`jungyang-guide` 슬롯을 사용하고 `renderOfferings`가 중양 전용 네 공양 체크를 표시합니다.
- `JUNGYANG_LEGACY_LABELS`: 제거한 정화수·향과 촛불·과일 권장 체크 및 통합 전 `jungyang-prayer-ancestors/peace`의 과거 이력 이름을 `partLabelOf`에서 유지합니다. 새 통합 체크 `jungyang-prayer-ancestors-peace`는 이들과 독립적입니다.
- `JUNGYANG_SERVICE_RECORDS`: 2026년 실제 봉행 완료 보고일·술 다섯 잔·식혜(후추차) 두 잔의 자리입니다. `renderJungyang`이 해당 연도 가족 화면에만 읽기 전용 `jungyang-cups-card`를 만들며 기본 체크를 수정하지 않습니다. 완료 보고는 초기 월 선택에도 사용합니다.
- `JUNGYANG_CELEBRANT`, `JUNGYANG_CHUKMUN`: 봉행자 `恩熩堂 金炯錫`, 한문·한국식 독음·구절별 뜻풀이의 14개 묶음과 문단 구분용 `null`입니다. 독음·뜻풀이에는 한글 성함 은호당 김형석을 유지하며 별도의 긴 해석 상수는 없습니다.
- `jungyangYearGanji`, `jungyangChukmunLines`, `jungyangChukmunText`, `jungyangChukmunDownloadText`: 선택 음력 연도의 간지를 각 구절의 `hanmun`·`reading`·`meaning`에 치환합니다. 화면과 TXT 모두 한문 한 줄·독음 한 줄·뜻풀이 한 줄 순서입니다.
- `renderJungyangGuide`의 `jungyang-jibang-card`: 합동지방 PNG 미리보기·저장과 `jibang.html` 링크. `jungyang-chukmun-card`는 구절별 한문·독음·뜻풀이와 Blob TXT 저장 버튼입니다. `jungyang-chukmun`의 각 `.chukmun-original`은 `lang="lzh"` 한문, 이어지는 `.chukmun-reading`은 `lang="ko"`의 13px 독음, `.chukmun-meaning`은 작은 뜻풀이이며 문단 간격을 유지합니다. 다른 행사·손님 화면에서는 안내 슬롯을 비웁니다.
- `start`는 완료를 반영한 최초 월을 고릅니다. `renderDone`에서 중양 완료를 새로 켜면 원래 중양 키에 저장하고 시월 초하루로 이동하며, 완료 취소나 수동 구월 열람은 이동시키지 않습니다.
- `styles.css`의 `@font-face`는 `Eunhodang Hanja` WOFF와 여섯 글자 `unicode-range`를 연결합니다. `.jungyang-chukmun-hanmun`의 첫 글꼴로 적용해 `恩熩堂 金炯錫`을 기기 기본 글꼴과 독립적으로 표시합니다.
- `jibang.html`은 원본 이미지의 비율을 유지하는 `object-fit:contain`으로 표시합니다. Fullscreen API 호출 후 설정을 숨기고 이미지 터치로 다시 열며, 미지원·실패 시 PNG 저장 대안을 안내합니다.
- 중양은 configured 상태지만 초하루 장보기·진설·6단계·18개 진척은 숨기고 DOM을 비웁니다. 완료·예물 기능은 유지합니다.

## 자료 기반 상차림 확장 (2026-10-23)
- rituals.js: RITUAL_LIBRARY의 공개 출처 메타데이터·행사 준비안·초하루 월별 설명. index.html은 app.js보다 먼저 defer로 불러옵니다.
- getRitualGuide, isSourceRitual, ritualCheckItems, renderRitualGuidance: ritual-reference(설명만)와 ritual-prep(체크 준비안) 슬롯. 행사 준비안에는 기존 초하루 구매/진설/6단계를 생성하지 않습니다. partLabelOf가 새 항목을 읽기 이름으로 표시합니다.

## 대보름 추가 (2026-10-24)
- HOLIDAYS.daeboreum은 정규 음력1월15일입니다. RITUAL_LIBRARY.events.daeboreum의 준비3체크와 출처/대안은 기존 렌더러를 재사용하며 새 준비 슬롯·서버 API는 만들지 않습니다. 성주·삼재·횡수막이의 출처 조건만 추가하고 configured 상태를 바꾸지 않습니다.

## 부분 준비 구조 (2026-10-24 후속)
- RITUAL_LIBRARY.events의 partialChecklist/pending은 일부 준비와 미확인 사항입니다. isPartialRitual·ritualCheckItems·renderRitualGuidance가 재사용한 family-prep 내부 준비표와 ritual-pending-card를 표시합니다. 전체configured는 기존checklist로만 판정합니다. renderEventPlan은 부분임을 고지하고 render는 미정행사의 donecard/clear-btn을 숨깁니다.

## 삼재 자료준비안 확장 (2026-10-24)
- RITUAL_LIBRARY.events.samjae는 partialChecklist대신 checklist10·steps1을 사용합니다. 신규muv1820출처가 개인당수량·음식·불참조건의 근거입니다. 기존렌더러/완료/예물기능을 재사용하며 old3항목id는 변경하지 않습니다.

## 조건별 자료구조 (2026-10-26)
- RITUAL_LIBRARY.events.dano의choices는단오/단군생신자료입니다. ritualChoiceKey/ritualOptionId/ritualPlan이선택을해석하고getRitualGuide/isPartialRitual/ritualCheckItems가현재조건의자료만반환합니다. allRitualCheckItems는숨겨진조건까지모아이력이름을보존합니다.
- renderRitualGuidance는ritual-reference에ritual-choice-card(기존seg.plan컴포넌트재사용)를만들고단오선택시에만ritual-prep를보입니다. label/snapshot/nameOfKey는mode선택의사람이읽는이력표현을지원합니다. 새CSS/외부컴포넌트는없습니다.

## 성주 고사 참고진행 (2026-10-26)
- RITUAL_LIBRARY.events.seongju는기존fruit체크+cake확인과stepTitle/steps6을가집니다. renderRitualGuidance는계획에stepTitle이있으면그제목을쓰고다른행사의기존제목은보존합니다. partialChecklist의준비집계와steps집계를섞지않습니다.

## 성주맞이 정리 카드·택일 후보 (2026-11-14)
- RITUAL_LIBRARY.events.seongju의 sections(rows/list/groups)는 `ritualSectionCard`가 `ritual-section-<id>` 카드로 그립니다. 라벨과 제목이 같으면 라벨을 생략하고, 체크박스·집계는 만들지 않습니다.
- `SON_EOPNEUN_LUNAR_DAYS`, `dayGanjiIndex`, `dayGanjiName`, `seongjuPickCandidates`는 손 없는 날·말날·돼지날만 계산합니다. 일진 기준은 `DAY_GANJI_ANCHOR`(2026-11-16 갑오일)이며 연·월과 무관하게 같은 60갑자를 씁니다.
- `renderSeongjuPicks`는 `ritual-pick-card`를 만들고, 은호당에게만 `ritual-pick-<날짜>` 버튼을 붙여 기존 `savePickedDate`로 `sangbogi:picked`에 저장합니다. 어머니·손님에게는 버튼이 없습니다.
- 준비10항목은 checklist이며 part 이름은 `ritual-seongju-<id>`, 경문6묶음은 `ritual-seongju-step-<id>`입니다. 기존 fruit/cake 체크 값은 키를 바꾸지 않고 그대로 읽습니다.

## 성주맞이와 초하루 분리 (2026-11-30)
- `FIRST_DAY_NEVER_SUBSTITUTED_BY`는 `seongju`만 담습니다. `maySubstituteFirstDay`·`substitutesFor`·`substituteFor`·`saveMonthPlan`·`renderEventPlan`이 이 집합을 봐서 대체 제안·수락을 막습니다.
- 성주맞이 탭·택일·`sangbogi:event:<연>-10:seongju` 차림은 명절과 같은 별도 기록으로 유지합니다. 시월 초하루(`sangbogi:cycle:<연>-10`)와 같은 달에 함께 있습니다.
