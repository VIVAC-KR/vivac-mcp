import httpx

from vivac_mcp.core.config import settings


class VivacApiError(Exception):
    """vivacapi-core 호출 실패(네트워크 오류 또는 2xx 아닌 응답)."""


# ponytail: 호출마다 새 AsyncClient — 커넥션 재사용 없음. MVP 트래픽 수준에선 무해,
# 트래픽 늘면 module-level client + lifespan에서 aclose()로 전환.
async def list_spots(
    *,
    q: str | None = None,
    region_province: str | None = None,
    category: list[str] | None = None,
    limit: int = 20,
) -> list[dict]:
    params: dict[str, str | int | list[str]] = {"limit": limit}
    if q:
        params["q"] = q
    if region_province:
        params["region_province"] = region_province
    if category:
        params["category"] = category

    async with httpx.AsyncClient(
        base_url=settings.vivacapi_base_url, timeout=10.0
    ) as client:
        response = await client.get("/v1/explore/spots", params=params)
    if response.status_code != 200:
        raise VivacApiError(
            f"list_spots failed: {response.status_code} {response.text}"
        )
    return response.json()["items"]


async def get_spot(uid: str) -> dict | None:
    async with httpx.AsyncClient(
        base_url=settings.vivacapi_base_url, timeout=10.0
    ) as client:
        response = await client.get(f"/v1/explore/spots/{uid}")
    if response.status_code == 404:
        return None
    if response.status_code != 200:
        raise VivacApiError(f"get_spot failed: {response.status_code} {response.text}")
    return response.json()
