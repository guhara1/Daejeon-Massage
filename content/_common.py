# 공통 페이지 빌더 — 구/동/역/생활권 페이지의 공통 골격을 제공한다.
# 본문(sections)은 각 모듈에서 페이지마다 고유하게 작성하며,
# 모든 페이지 하단에는 공통 요금 블록(PRICING)과 예약 CTA가 붙는다.
from .site import PHONE, PHONE_DISPLAY
from .pricing import PRICING

# 구 슬러그 → (한글명, 영문 path slug) 매핑
GU = {
    "dong-gu": "동구",
    "jung-gu": "중구",
    "seo-gu": "서구",
    "yuseong-gu": "유성구",
    "daedeok-gu": "대덕구",
}


def cta(text="방문 위치와 희망 시간을 알려주시면 가능 여부를 바로 확인해 드립니다."):
    return f"""
<section class="cta">
<h2>예약문의</h2>
<p>{text}</p>
<a class="cta-phone" href="tel:{PHONE}">{PHONE_DISPLAY}</a>
</section>
"""


def page(path, title, desc, h1, sections, breadcrumb, extra_head="", with_pricing=True, cta_text=None):
    """공통 페이지 dict 생성. sections 뒤에 요금 블록과 CTA를 자동으로 붙인다."""
    body = sections
    if with_pricing:
        body += PRICING
    body += cta(cta_text) if cta_text else cta()
    out = {
        "path": path,
        "title": title,
        "desc": desc,
        "h1": h1,
        "body": body,
        "breadcrumb": breadcrumb,
    }
    if extra_head:
        out["extra_head"] = extra_head
    return out


def dong_page(gu_slug, slug, name, title, desc, h1, sections):
    """대표동 페이지. path: /daejeon/{gu}/{slug}/"""
    gu_name = GU[gu_slug]
    return page(
        path=f"daejeon/{gu_slug}/{slug}/",
        title=title, desc=desc, h1=h1, sections=sections,
        breadcrumb=[("지역별 안내", "/daejeon/"), (gu_name, f"/daejeon/{gu_slug}/"), (name, None)],
    )


def station_page(slug, name, title, desc, h1, sections):
    """역세권 페이지. path: /daejeon/station/{slug}/"""
    return page(
        path=f"daejeon/station/{slug}/",
        title=title, desc=desc, h1=h1, sections=sections,
        breadcrumb=[("역세권 안내", "/daejeon/station/"), (name, None)],
    )


def area_page(slug, name, title, desc, h1, sections):
    """생활권 페이지. path: /daejeon/area/{slug}/"""
    return page(
        path=f"daejeon/area/{slug}/",
        title=title, desc=desc, h1=h1, sections=sections,
        breadcrumb=[("생활권 안내", "/daejeon/area/"), (name, None)],
    )


def gu_page(gu_slug, title, desc, h1, sections):
    """구 허브 페이지. path: /daejeon/{gu}/"""
    gu_name = GU[gu_slug]
    return page(
        path=f"daejeon/{gu_slug}/",
        title=title, desc=desc, h1=h1, sections=sections,
        breadcrumb=[("지역별 안내", "/daejeon/"), (gu_name, None)],
    )
