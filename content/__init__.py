# 전체 페이지 목록 집계
from . import (
    main, areas,
    dong_donggu, dong_junggu, dong_seogu, dong_yuseong, dong_daedeok,
    stations, living,
    themes, info, magazine, about,
)

PAGES = (
    [main.PAGE]
    + areas.PAGES
    + dong_donggu.PAGES + dong_junggu.PAGES + dong_seogu.PAGES
    + dong_yuseong.PAGES + dong_daedeok.PAGES
    + stations.PAGES + living.PAGES
    + themes.PAGES + info.PAGES + magazine.PAGES
    + [about.PAGE]
)
