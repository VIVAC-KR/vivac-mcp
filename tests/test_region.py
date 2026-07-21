from vivac_mcp.core.region import resolve_region_candidates


def test_abbreviation_expands_to_all_fullname_variants():
    assert resolve_region_candidates("강원") == ["강원도", "강원특별자치도"]


def test_single_variant_abbreviation():
    assert resolve_region_candidates("경남") == ["경상남도"]


def test_unmapped_input_passes_through_as_is():
    assert resolve_region_candidates("경상남도") == ["경상남도"]
    assert resolve_region_candidates("어딘가") == ["어딘가"]
