# vivacapi-core의 core/region.py(SIDO_ABBR)를 그대로 복제한 것 — vivacapi-core는
# 풀네임→약칭 단방향만 제공하고(docs/plan.md 공백 #2), 그쪽을 고치는 대신 이 repo에
# 역매핑을 두기로 했다(docs/plan.md 4항 설계 방향). vivacapi-core를 패키지로 의존하지
# 않으므로(공개 API만 호출) import가 아니라 복제 유지.
SIDO_ABBR: dict[str, str] = {
    "서울특별시": "서울",
    "부산광역시": "부산",
    "대구광역시": "대구",
    "인천광역시": "인천",
    "광주광역시": "광주",
    "대전광역시": "대전",
    "울산광역시": "울산",
    "세종특별자치시": "세종",
    "경기도": "경기",
    "강원도": "강원",
    "강원특별자치도": "강원",
    "충청북도": "충북",
    "충청남도": "충남",
    "전라북도": "전북",
    "전북특별자치도": "전북",
    "전라남도": "전남",
    "경상북도": "경북",
    "경상남도": "경남",
    "제주특별자치도": "제주",
}

# 약칭 하나에 풀네임이 여러 개 매핑될 수 있다(강원도/강원특별자치도 → 강원 등, 행정구역
# 개편 전후 명칭이 DB에 섞여 있을 수 있어서). region_province 필터는 exact match 단일값만
# 받으므로(vivacapi-core crud/spot.py) 후보 전체를 순회 조회해서 병합해야 한다.
_REGION_FULLNAMES: dict[str, list[str]] = {}
for _fullname, _abbr in SIDO_ABBR.items():
    _REGION_FULLNAMES.setdefault(_abbr, []).append(_fullname)


def resolve_region_candidates(raw: str) -> list[str]:
    """유저 입력 지역명을 vivacapi-core region_province 조회에 쓸 후보 풀네임 목록으로 변환.

    약칭(예: "경남")이면 매핑된 풀네임 전체를, 이미 풀네임이거나 매핑에 없는 입력이면
    원본 그대로를 단일 후보로 반환한다(매핑 밖 입력은 core에서 0건으로 나올 수 있음 —
    docs/plan.md 공백 #2, 아직 알려진 리스크).
    """
    return _REGION_FULLNAMES.get(raw, [raw])
