#!/usr/bin/env python3
"""(선택) 구글 Indexing API 통보 — 구글은 IndexNow 미참여이므로 별도 사용.

주의: 구글 Indexing API는 공식적으로 JobPosting / BroadcastEvent 페이지를 위한
API입니다. 일반 페이지에도 URL_UPDATED 호출이 동작하는 경우가 많지만 보장되지는
않습니다. 가장 확실한 일반 색인 경로는 Search Console 사이트맵 제출입니다.

준비:
  1. Google Cloud 프로젝트 → "Indexing API" 사용 설정
  2. 서비스 계정 생성 후 JSON 키 다운로드 → tools/service_account.json 로 저장
  3. Search Console에서 해당 서비스 계정 이메일을 '소유자'로 추가
  4. pip install google-auth requests
  5. python tools/google_indexing.py [URL ...]   (인자 없으면 sitemap.xml 전체)
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CRED = os.path.join(ROOT, "tools", "service_account.json")
SCOPES = ["https://www.googleapis.com/auth/indexing"]
ENDPOINT = "https://indexing.googleapis.com/v3/urlNotifications:publish"


def sitemap_urls():
    xml = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    return re.findall(r"<loc>([^<]+)</loc>", xml)


def main(urls):
    if not os.path.exists(CRED):
        sys.exit("tools/service_account.json 이 없습니다. README의 준비 단계를 보세요.")
    try:
        from google.oauth2 import service_account
        from google.auth.transport.requests import AuthorizedSession
    except ImportError:
        sys.exit("pip install google-auth requests 가 필요합니다.")
    creds = service_account.Credentials.from_service_account_file(CRED, scopes=SCOPES)
    session = AuthorizedSession(creds)
    for u in urls:
        r = session.post(ENDPOINT, json={"url": u, "type": "URL_UPDATED"})
        print(f"{r.status_code}  {u}")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a.startswith("http")]
    main(args if args else sitemap_urls())
