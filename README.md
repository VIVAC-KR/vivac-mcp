# vivac-mcp

> `docs/`는 `vivac-cowork` 저장소의 공유 문서 폴더를 가리키는 로컬 심볼릭 링크입니다(git에는 존재하지 않음). 설정 방법은 `vivac-cowork/SYMLINK-SETUP.md` 참고.

캠퍼를 위한 백패킹/캠핑 스팟 데이터를 자연어로 검색하는 원격 MCP 서버. [VIVAC](https://vivac.app) 공개 API(`vivacapi-core`)를 감싼다.

> ✅ 배포됨 — `https://mcp.vivac.app`

## 사용법

### Claude / Claude Desktop

1. Settings → Connectors → **Add custom connector**
2. URL 입력: `https://mcp.vivac.app/mcp`
3. 대화창에서 물어보면 끝:

```
경남에 백패킹 갈만한 곳 있어? 나 차 없어
```

> Pro/Max/Team/Enterprise 플랜 필요 (Claude Connectors 공통 제약).

### Claude Code

```bash
claude mcp add vivac-mcp https://mcp.vivac.app/mcp --transport http
```

### 그 외 원격 MCP를 지원하는 LLM (OpenAI Responses API, Gemini API 등)

`mcp_servers`/`type: "mcp"` 등 각 API의 원격 MCP tool 설정에 위 URL을 그대로 등록하면 된다.

## 제공 도구

**`search_backpacking_spots(region?, keywords?, category?, limit?)`**
지역/키워드/카테고리로 스팟을 찾아 상세 정보(주소, 테마, 편의시설, 예약 링크 등)를 반환한다.

- `region`: "경남"처럼 약칭도 인식(내부에서 정식 지명으로 변환)
- 대중교통 접근성 데이터는 아직 없음 — "차 없이 갈 수 있나"류 질문엔 모델이 확인 필요하다고 답하도록 tool 설명에 명시해뒀다.

## 로컬 실행

```bash
uv sync
uv run vivac-mcp        # streamable-http, 기본 포트 8080
uv run pytest            # 테스트
```

`vivacapi-core`를 로컬에서 같이 띄운 상태여야 실제 검색 결과가 나온다(`VIVACAPI_BASE_URL` 환경변수로 주소 지정, 기본값 `http://localhost:8000`).

## Docker

```bash
docker build -t vivac-mcp .
docker run -p 8080:8080 -e MCP_HOST=0.0.0.0 vivac-mcp
```

## 설계 문서

- [docs/plan.md](docs/plan.md) — 이 MCP 서버 자체의 기획/설계 근거
- [docs/cli-plan.md](docs/cli-plan.md) — 비개발자 대상 독립 CLI 제품 기획(후속)
