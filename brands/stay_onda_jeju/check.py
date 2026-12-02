#!/usr/bin/env python3
"""@stay_onda_jeju 금지어 검사. 초안에 쓰면 안 되는 단어가 있으면 줄 번호와 함께 표시하고 exit 1."""
import re
import sys

BANNED = {
    "자쿠지": r"자\s*쿠\s*지|jacuzzi|스파\s*욕조|월풀",
    "온돌": r"온\s*돌",
    "귤나무": r"(감\s*)?귤\s*나\s*무",
    "크리스마스 트리 (미확정)": r"크리스마스\s*트리|트리\s*장식|christmas\s*tree",
}


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "-"
    text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        for label, pat in BANNED.items():
            for m in re.finditer(pat, line, re.IGNORECASE):
                hits.append((n, label, m.group(0), line.strip()))
    if not hits:
        print("PASS  금지어 없음")
        return 0
    for n, label, word, line in hits:
        print(f"FAIL  {n}행  [{label}] '{word}'  ->  {line}")
    print(f"\n{len(hits)}건. 해당 표현을 빼거나 확인된 사실로 바꿔야 함.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
