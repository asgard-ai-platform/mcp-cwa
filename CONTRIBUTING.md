# Contributing to MCP CWA

Thank you for your interest in contributing! This guide will help you get started.

## Getting Started

1. Fork and clone the repository
2. Set up your environment:

```bash
uv venv && source .venv/bin/activate
uv pip install -e .
cp .env.example .env
# Add your CWA API key to .env
export CWA_API_KEY=CWA-your-authorization-code
```

3. Verify the setup:

```bash
CWA_API_KEY=CWA-xxx python3 mcp_server.py
```

## Adding New Tools

1. Identify the dataset ID from the [CWA Open Data Swagger](https://opendata.cwa.gov.tw/dist/opendata-swagger.html)
2. Add the endpoint to `config/settings.py` ENDPOINTS dict
3. Create a new tool function in the appropriate `tools/*_tools.py` file
4. Follow the existing pattern:
   - Use `@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))`
   - Synchronous `def`, not `async def`
   - Return `dict`, never raise exceptions
   - Use `pydantic.Field(description=...)` for parameters
   - Use `_is_set()` for parameter truthiness checks
5. Add E2E test case in `tests/test_all_tools.py`
6. Update tool count in `_tests/test_tools_mock.py`

## Running Tests

```bash
# Unit tests (no API key needed)
python3 -m pytest _tests/test_tools_mock.py -v

# E2E tests (requires CWA_API_KEY)
CWA_API_KEY=CWA-xxx python3 tests/test_all_tools.py
```

## Commit Messages

Use conventional commits: `feat:`, `fix:`, `docs:`, `test:`, `chore:`.
