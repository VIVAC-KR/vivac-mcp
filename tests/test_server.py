from vivac_mcp import server


async def test_region_abbreviation_merges_all_fullname_candidates(monkeypatch):
    spots_by_region = {
        "강원도": [{"uid": "spot_1"}],
        "강원특별자치도": [{"uid": "spot_2"}],
    }

    async def fake_list_spots(*, q, region_province, category, limit):
        return spots_by_region.get(region_province, [])

    async def fake_get_spot(uid):
        return {"uid": uid, "title": f"title-{uid}"}

    monkeypatch.setattr(server, "list_spots", fake_list_spots)
    monkeypatch.setattr(server, "get_spot", fake_get_spot)

    result = await server.search_backpacking_spots(region="강원", limit=5)

    assert {spot["uid"] for spot in result} == {"spot_1", "spot_2"}


async def test_no_region_queries_once_without_filter(monkeypatch):
    seen_region_provinces = []

    async def fake_list_spots(*, q, region_province, category, limit):
        seen_region_provinces.append(region_province)
        return [{"uid": "spot_1"}]

    async def fake_get_spot(uid):
        return {"uid": uid}

    monkeypatch.setattr(server, "list_spots", fake_list_spots)
    monkeypatch.setattr(server, "get_spot", fake_get_spot)

    result = await server.search_backpacking_spots(limit=5)

    assert seen_region_provinces == [None]
    assert result == [{"uid": "spot_1"}]


async def test_spot_not_found_during_fanout_is_dropped(monkeypatch):
    async def fake_list_spots(*, q, region_province, category, limit):
        return [{"uid": "spot_1"}, {"uid": "spot_missing"}]

    async def fake_get_spot(uid):
        return None if uid == "spot_missing" else {"uid": uid}

    monkeypatch.setattr(server, "list_spots", fake_list_spots)
    monkeypatch.setattr(server, "get_spot", fake_get_spot)

    result = await server.search_backpacking_spots(limit=5)

    assert result == [{"uid": "spot_1"}]
