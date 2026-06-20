#!/usr/bin/env python3
"""IndexNow 일괄/단건 색인 통보 — 빙·네이버·얀덱스 즉시 반영.

한 번 제출하면 IndexNow에 참여하는 검색엔진(Bing, Naver, Yandex, Seznam)에
동시에 전달됩니다. (구글은 IndexNow 미참여 → tools/google_indexing.py 사용)

사용법:
  python tools/indexnow.py                # sitemap.xml의 모든 URL 통보
  python tools/indexnow.py https://daejeon-massage.pages.dev/daejeon/seo-gu/dunsan-dong/ ...
                                          # 특정 URL만 통보(글 올릴 때마다)

준비:
  1. python build.py 실행 → 루트에 {KEY}.txt 키 파일과 sitemap.xml 생성
  2. 배포(키 파일이 실제 도메인 루트에서 200 OK로 열려야 함)
  3. 이 스크립트 실행
"""
import json
import os
import re
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from content.site import BASE_URL, INDEXNOW_KEY  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = BASE_URL.rstrip("/")
HOST = re.sub(r"^https?://", "", BASE)
ENDPOINT = "https://api.indexnow.org/IndexNow"
KEY_LOCATION = f"{BASE}/{INDEXNOW_KEY}.txt"


def sitemap_urls():
    path = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(path):
        sys.exit("sitemap.xml 이 없습니다. 먼저 `python build.py` 를 실행하세요.")
    xml = open(path, encoding="utf-8").read()
    return re.findall(r"<loc>([^<]+)</loc>", xml)


def submit(urls):
    urls = [u for u in urls if u.startswith(BASE)]
    if not urls:
        sys.exit("통보할 URL이 없습니다. (도메인이 BASE_URL과 일치해야 합니다)")
    payload = {
        "host": HOST,
        "key": INDEXNOW_KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": urls,
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT, data=data,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    print(f"IndexNow 제출: {len(urls)}개 URL → {ENDPOINT}")
    print(f"  host={HOST}  keyLocation={KEY_LOCATION}")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(f"  응답: HTTP {resp.status} {resp.reason}")
            print("  (200/202 = 정상 접수)")
    except urllib.error.HTTPError as e:
        print(f"  HTTP {e.code}: {e.read().decode('utf-8', 'ignore')}")
        print("  403이면 키 파일이 도메인 루트에서 안 열리는지 확인하세요.")
        sys.exit(1)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a.startswith("http")]
    submit(args if args else sitemap_urls())
