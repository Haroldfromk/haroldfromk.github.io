# SVG 다이어그램 규칙

포스트용 다이어그램은 SVG 로 그린 뒤 cairosvg 로 PNG 변환한다.

## 색상과 폰트

- 배경은 투명으로 둔다(배경 `<rect>`를 그리지 않는다). 블로그 라이트/다크 테마 둘 다에서 읽혀야 한다
- 색은 CSS 변수를 쓰지 말고 값을 하드코딩한다. 두 가지 색만 쓴다
  - 기본 선과 글자: 회색 `#71717A`
  - 강조(그림에서 말하고 싶은 쪽): 청록 `#0D9488`, 강조 상자 안쪽은 `rgba(13,148,136,0.08)`
  - 덜 중요한 설명 글자는 같은 회색에 opacity 0.7~0.85
  - 흰색(`white`, `#fff`)처럼 밝은 색으로 채우지 않는다. 배경이 투명이라 다크 테마에서 그 상자만 하얗게 튄다. 회색 상자는 `fill="none"`, 청록 상자는 `rgba(13,148,136,0.08)`, 속이 찬 점은 `#71717A`로 채운다(check_svg.py 가 ERROR 로 잡는다)
- 선 굵기 2, 강조 2.5. 상자는 모서리 rx 12. 점선(`stroke-dasharray="6 5"`)은 "가리키기만 함", "나중에", "물어보기"처럼 약한 관계에 쓴다
- StreamDeck 시리즈의 기존 그림(`touchdeck-structure.png`)이 기준 모양이다
- 모든 `<text>` 요소의 font-family 에 `Noto Sans CJK KR, monospace` 를 넣는다
  - 한 줄이라도 빠지면 그 줄의 한글이 두부 박스로 깨진다. 전체 라인을 개별 확인한다
- 이모지 금지. cairosvg 가 컬러 이모지를 렌더링하지 못한다

## 레이아웃

- 두 text 요소의 bounding box 가 겹치지 않아야 한다
- 같은 y 좌표에 x 범위가 겹치는 라벨이 없는지 확인한다

## 변환

```bash
/opt/homebrew/bin/python3.12 -I ${CLAUDE_SKILL_DIR}/scripts/check_svg.py <name>.svg
```

- 위 규칙(폰트, 이모지, 배경, CSS 변수, 색, 라벨 겹침, 글자 크기)을 검사하고, ERROR 가 0개일 때만 viewBox 의 2배 크기로 같은 이름의 PNG 를 만든다. 만든 PNG 경로가 마지막 줄에 나온다
- ERROR 는 0개가 될 때까지 SVG 를 고친다. WARN 은 고칠지 판단해서 정하고, 남기면 이유를 보고한다. overlap 은 글자 수로 어림한 값이라 PNG 에서 실제로 겹치는지 본다
- cairosvg 는 python3.12 에만 깔려 있다(기본 python3 에는 없다)
- viewBox 는 너비 760 정도로 그리고 두 배로 뽑는다. 글자는 11.5~17 사이

## 확인

변환 후 반드시 PNG 를 Read 로 열어서 눈으로 확인한다. SVG 소스 재검토나 font-family grep, check_svg.py 통과만으로는 부족하다.

확인이 끝난 PNG 는 `assets/images/upload/` 에 넣고 `uploadimg` 로 올린다.

확인이 끝난 SVG 원본은 버리지 말고 `~/Documents/Workspace/blog-notes/<앱>/diagrams/` 에 PNG 와 같은 이름으로 남긴다(블로그 저장소 안에는 두지 않는다).
