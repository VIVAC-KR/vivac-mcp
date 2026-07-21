import asyncio

from mcp.server.fastmcp import FastMCP
from starlette.requests import Request
from starlette.responses import JSONResponse

from vivac_mcp.client import get_spot, list_spots
from vivac_mcp.core.config import settings
from vivac_mcp.core.region import resolve_region_candidates

mcp = FastMCP(
    "vivac-mcp",
    host=settings.mcp_host,
    port=settings.mcp_port,
)


# 배포 파이프라인의 헬스체크(vivacapi-core deploy.yml과 동일 패턴)가 찌를 엔드포인트 —
# FastMCP는 /mcp 경로만 기본 제공해 별도로 붙여야 한다.
@mcp.custom_route("/health", methods=["GET"])
async def health(_request: Request) -> JSONResponse:
    return JSONResponse({"status": "ok"})


@mcp.tool()
async def search_backpacking_spots(
    region: str | None = None,
    keywords: str | None = None,
    category: list[str] | None = None,
    limit: int = 5,
) -> list[dict]:
    """VIVAC 백패킹/캠핑 스팟을 조건에 맞게 검색해 상세 정보를 반환한다.

    이 도구가 반환한 필드 밖의 정보(예약 가능 여부, 실제 대중교통 접근 방법 등)는
    절대 지어내지 말 것. 특히 대중교통 접근성(차 없이 갈 수 있는지)은 구조화된
    필드가 없으므로, 관련 질문에는 반환된 address/nearby_facilities만 근거로 삼고
    "확인이 필요하다"고 답변에 명시할 것.
    """
    candidates = resolve_region_candidates(region) if region else [None]

    merged: dict[str, dict] = {}
    for region_province in candidates:
        items = await list_spots(
            q=keywords,
            region_province=region_province,
            category=category,
            limit=limit,
        )
        for item in items:
            merged.setdefault(item["uid"], item)
        if len(merged) >= limit:
            break

    uids = list(merged)[:limit]
    details = await asyncio.gather(*(get_spot(uid) for uid in uids))
    return [detail for detail in details if detail is not None]


def main() -> None:
    mcp.run(transport="streamable-http")


if __name__ == "__main__":
    main()
