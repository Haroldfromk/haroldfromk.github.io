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

## 그림 중심 그림

글자가 많은 설명 그림(상자 안에 문장, 표 같은 구성)은 그대로 쓴다. 다만 한 글이 그런 그림으로만 채워지지 않게, 모양으로 읽히는 그림을 섞는다 (2026-12-08 해롤드 결정, MCP (3)).

- 대상: 비유(USB-C 플러그처럼), 어디에 무엇이 있나(로컬과 원격), 위험이 어디로 번지나, 시간에 따라 바뀌는 흐름
- 아이콘과 모양(노트북, 창, 서버, 구름, 파일, 열쇠)으로 그린다. 그림 위에 긴 제목이나 부제, 설명 문장을 두지 않는다
- 그래도 라벨 없는 그림은 안 된다. 짧은 라벨 세 가지는 꼭 단다
  1. 각 모양이 무엇인지 ("MCP 서버", "내 컴퓨터")
  2. 화살표가 무엇을 나르는지 ("도구 목록", "stdio", "HTTP")
  3. 받는 쪽이 무엇인지 ("앱의 소켓: MCP 클라이언트", "모델")
- 라벨은 두세 단어. 색과 폰트, 겹침 규칙은 위와 같고 check_svg.py 로 똑같이 검사한다
- 그림만으로 다 말하려 하지 않는다. 본문 문단이 설명을 맡고, 그림은 그 문단을 한눈에 보이게 한다

아이콘은 `scripts/svg_icons.py` 에 모아 두었다. 생성 스크립트에서 이렇게 불러 쓴다.

```python
import sys
sys.path.insert(0, '/Users/dongik/Documents/Workspace/blog/.claude/skills/blog-post/scripts')
from svg_icons import *   # t, r, l, path, group, write_svg, laptop, window, server, cloud, ...
```

어떤 아이콘이 있는지는 갤러리로 본다.

```bash
/opt/homebrew/bin/python3.12 -I ${CLAUDE_SKILL_DIR}/scripts/svg_icons.py --gallery <out>.svg
```

필요한 아이콘이 없으면 그 글의 생성 스크립트에서 그리고, 다시 쓸 만하면 svg_icons.py 에 옮긴다. 예시: `~/Documents/Workspace/blog-notes/MCP/diagrams/gen-S03-pictures.py`

### 움직이는 그림

순서가 핵심인 대목(무엇이 생기고 사라지는지, 번호가 바뀌는지)은 정지 그림 대신, 또는 정지 그림 앞에 움직이는 그림을 둔다.

- 형식은 animated WebP. GIF 는 반투명 가장자리가 다크 테마에서 깨지고, APNG 는 uploadimg 의 pngquant 를 거치며 첫 프레임만 남는다
- 순서: 프레임마다 SVG 를 만들고(같은 viewBox) → 하나씩 check_svg.py 로 PNG → `make_webp(png 목록, 출력.webp, 프레임별 ms)` 로 묶는다
- 프레임은 1~1.5초, 마지막 프레임은 두 배로 길게 둔다. 사라진 것은 점선과 opacity 0.5 로 남겨 무엇이 갔는지 보이게 한다
- 프레임 라벨에도 위 세 가지 라벨 규칙을 지키고, 프레임마다 지금 무슨 일인지 한 줄을 단다
- 확인은 PNG 를 다크 배경에 한 장으로 이어 붙여(contact sheet) 본다. 마지막에 WebP 를 열어 프레임 수와 투명도(RGBA)를 확인한다
- 실제 실행을 줄이거나 합쳐 그렸으면(두 번 돌린 것을 한 번으로) 본문에 그렇다고 적는다. 한순간에 끝나는 일을 느리게 그렸을 때도 적는다. 안 적으면 한쪽이 더 빠른 것처럼 읽힌다
- 두 방식을 견줄 때는 좌우에 같은 화면을 두고 같은 동작에서 함께 시작해 같은 결과로 끝낸다. 예시: `~/Documents/Workspace/blog-notes/Ttobokki/diagrams/gen-ttobokki-07.py`
- WebP 도 PNG 와 같이 `assets/images/upload/` 에 넣는다. 프레임 SVG 는 `diagrams/frames/` 에 남긴다

## 확인

변환 후 반드시 PNG 를 Read 로 열어서 눈으로 확인한다. SVG 소스 재검토나 font-family grep, check_svg.py 통과만으로는 부족하다. 다크 배경 `(24,24,27)` 위에 얹어서도 본다.

확인이 끝난 PNG 와 WebP 는 `assets/images/upload/` 에 넣고 `uploadimg` 로 올린다.

확인이 끝난 SVG 원본은 버리지 말고 `~/Documents/Workspace/blog-notes/<앱>/diagrams/` 에 PNG 와 같은 이름으로 남긴다(블로그 저장소 안에는 두지 않는다).
