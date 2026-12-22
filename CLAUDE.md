# 은호당 상차림 — Claude 지침

이 프로젝트의 사실 문서는 `.kiro/steering/`과 `docs/`에 있다. 작업 전에 읽고, 고친 뒤에는 `.kiro/steering/maintenance.md`의 규칙대로 문서를 갱신한다.

@AGENTS.md
@.kiro/steering/product.md
@.kiro/steering/tech.md
@.kiro/steering/structure.md
@.kiro/steering/maintenance.md

## 이 프로젝트의 디자인 기준

기준은 **Astryx Stone 0.7.16**이며, 프로젝트의 `DESIGN.md`에서 선택 이유와 화면별 결정을 확인한다. Apple 휴먼 인터페이스 가이드라인(HIG)은 Astryx가 정하지 않는 접근성·동작·반응형 동작의 보조 기준이다. 이전 Mastercard 계열 `DESIGN.md`는 역사적 참고 자료일 뿐 현재 스타일 기준이 아니다.

- 색: Astryx의 `--color-*`와 `--color-background-*`를 직접 사용한다. 기존 `--ink`, `--page`, `--card`, `--brass-*`, `--cinnabar-*`는 기존 화면의 의미를 보존하는 별칭이며, 색 값은 테마 토큰에 연결한다. 경고·구매 표시는 계속 빨강 계열(`--cinnabar-*`)로 의미를 유지한다. 밝기는 기기의 `prefers-color-scheme`을 따른다. 저장된 `sangbogi:theme`은 읽지 않고 지운다.
- 모양: Astryx의 `--radius-*`, `--shadow-*`를 기준으로 카드·시트·버튼을 구성한다. 위 막대의 유리 효과는 기존 HIG 보조 스타일을 유지한다.
- 글자: `--font-family-*`와 `--text-*` 단계에 맞추고, 한국어 폴백(`Pretendard`, `Apple SD Gothic Neo`, `Noto Sans KR`)을 테마 글꼴 뒤에 둔다. 한글이 어절 중간에서 끊기지 않도록 `word-break: keep-all`을 유지한다.
- 누르는 곳은 44px 이상, 포커스 링은 3px 이상이며 `--color-info` 같은 의미 토큰을 쓴다. `prefers-reduced-motion`·`prefers-reduced-transparency`, 라이트·다크 모드, 안전 영역과 360px 화면을 확인한다.
- `styles.css`는 Astryx 토큰을 시각적 기준으로 삼고, HIG 보조 규칙은 접근성·플랫폼 동작만 정한다.
- 정보를 담은 글자에는 `--stone`을 쓰지 않는다. 안내문은 `--ink-2`, 덜 중요한 힌트는 `--ink-3`.
- 축문·기도문의 Gowun Batang(세리프)과 한문 전용 글꼴 `Eunhodang Hanja`는 내용 글꼴이라 그대로 둔다. 붓글씨 서명 PNG는 다크 모드에서만 색을 뒤집어 보여준다.

## 프론트엔드 참고

아래 자료는 세 경우에만 꺼낸다. 새 페이지를 만들 때, 내가 디자인이 별로라고 할 때, 내가 아래 사이트 이름을 직접 말할 때. 작은 수정은 참고하지 말고 그냥 한다.

### 1. 스타일
- styles.refero.design (실제 서비스 2천 곳의 색, 글꼴, 간격을 AI용 DESIGN 파일로 정리한 곳)이나 github.com/VoltAgent/awesome-design-md (브랜드 74곳 모음)에서 제품 성격에 맞는 DESIGN 파일(.md)을 고른다.
- 고른 파일은 프로젝트 루트에 넣고, 프로젝트 CLAUDE.md에서 @로 불러온다.
- 그다음부터 색, 글꼴, 간격은 그 파일을 따른다.

### 2. 컴포넌트
- 21st.dev부터 본다. 21st.dev MCP가 연결돼 있으면 바로 불러 쓴다.
- 코드 복사는 무료 한도가 하루 2개다. MCP를 부르기 전에 무엇을 찾는지 먼저 말한다.
- 그다음 component.gallery에서 같은 컴포넌트를 다른 디자인 시스템은 어떻게 만들었는지 보고 기준을 잡는다.

### 3. 모션
- kinetics.colorion.co에서 효과에 맞는 프롬프트나 React 코드를 가져온다. 튕기는 정도는 조절 가능하다.

### 4. 마무리
- 다 만들었는데 어색하면 impeccable.style의 polish로 다듬고, 과하면 distill로 덜어낸다. 설치는 /plugin marketplace add pbakaus/impeccable.

### 지킬 것
- 프로젝트에 이미 있는 디자인 시스템과 컴포넌트가 먼저다. 바깥 자료는 아직 정해지지 않은 부분만 채운다.
- 필요한 MCP, 스킬, CLI가 없으면 설치할지 먼저 묻는다. 있는 척 흉내 내지 않는다.
- 페이지 내용을 읽지 못하면 멈추고 붙여넣어 달라고 한다. 기억으로 채우지 않는다.
- 바깥 자료를 쓸 때마다 어디서 무엇을 가져와 무엇을 바꿨는지 알린다.
