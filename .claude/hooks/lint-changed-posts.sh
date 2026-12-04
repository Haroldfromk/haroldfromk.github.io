#!/bin/bash
# Stop 훅: 최근 60분 안에 바뀐 글(_posts의 커밋 안 된 .md)만 lint_post.py로 검사한다.
# ERROR가 있으면 exit 2로 멈추지 않게 하고 stderr를 Claude에게 넘긴다. 링크 검사는 느려서 넣지 않는다.
input=$(cat)
if [ "$(printf '%s' "$input" | jq -r '.stop_hook_active // false')" = "true" ]; then exit 0; fi
cd "$CLAUDE_PROJECT_DIR" || exit 0
files=()
while IFS= read -r f; do
  [ -n "$(find "$f" -mmin -60 2>/dev/null)" ] && files+=("$f")
done < <(git status --porcelain -- _posts | sed -E 's/^.. //; s/^"(.*)"$/\1/' | grep '\.md$')
[ ${#files[@]} -eq 0 ] && exit 0
out=$(python3 .claude/skills/blog-post/scripts/lint_post.py "${files[@]}" 2>&1)
if [ $? -ne 0 ]; then
  printf '%s\n' "$out" | grep -E 'ERROR \[' >&2
  echo "블로그 글 lint에 ERROR가 있다. 고치고 끝낸다." >&2
  exit 2
fi
exit 0
