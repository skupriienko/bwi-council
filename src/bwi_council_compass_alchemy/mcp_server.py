"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for bwi-council-compass-alchemy."""

from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from .engine import (
    find_geodesic_path,
    resolve_values_compass,
    run_inner_council,
    spark_idea_catalyst,
    transform_narrative_alchemy,
)
from .license_guard import check_license_status

MCP_PROTOCOL_VERSION = "2026-07-28"
SERVER_NAME = "bwi-council-compass-alchemy-mcp"
SERVER_VERSION = "0.1.0"
MAX_PAYLOAD_BYTES = 4 * 1024 * 1024  # 4 MiB payload guard

TOOLS: list[dict[str, Any]] = [
    {
        "name": "run_inner_council",
        "description": "Simulate Inner Council (#14) multi-archetype boardroom debate.",
        "inputSchema": {
            "type": "object",
            "properties": {"dilemma": {"type": "string"}},
            "required": ["dilemma"],
        },
    },
    {
        "name": "resolve_values_compass",
        "description": "Resolve Values Compass (#15) trade-off via cosine alignment.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "speed": {"type": "number"},
                "rigor": {"type": "number"},
                "autonomy": {"type": "number"},
                "safety": {"type": "number"},
            },
            "required": ["speed", "rigor", "autonomy", "safety"],
        },
    },
    {
        "name": "transform_narrative_alchemy",
        "description": "Transform hero and obstacle into a 5-act Narrative Alchemy (#16) arc.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "hero": {"type": "string"},
                "obstacle": {"type": "string"},
            },
            "required": ["hero", "obstacle"],
        },
    },
    {
        "name": "find_geodesic_path",
        "description": "Find shortest conceptual path between distant domains.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "source": {"type": "string"},
                "target": {"type": "string"},
            },
            "required": ["source", "target"],
        },
    },
    {
        "name": "spark_idea_catalyst",
        "description": "Generate deterministic Idea Catalyst (#17) TRIZ/BWI spark.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "domain": {"type": "string"},
                "seed": {"type": "integer", "default": 0},
            },
            "required": ["domain"],
        },
    },
    {
        "name": "check_license_status",
        "description": "Check offline commercial/community license status.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "license_key": {"type": "string"},
                "employees": {"type": "integer"},
                "arr_usd": {"type": "integer"},
            },
        },
    },
]


def _jsonrpc_result(req_id: Any, result: Any) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _jsonrpc_error(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _tool_text_response(data: dict[str, Any], is_error: bool = False) -> dict[str, Any]:
    return {
        "content": [{"type": "text", "text": json.dumps(data, sort_keys=True)}],
        "isError": is_error,
    }


def _dispatch_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "run_inner_council":
        return _tool_text_response(run_inner_council(str(arguments.get("dilemma", ""))).to_dict())
    if name == "resolve_values_compass":
        res = resolve_values_compass(
            float(arguments["speed"]),
            float(arguments["rigor"]),
            float(arguments["autonomy"]),
            float(arguments["safety"]),
        )
        return _tool_text_response(res.to_dict())
    if name == "transform_narrative_alchemy":
        arc = transform_narrative_alchemy(
            str(arguments.get("hero", "")),
            str(arguments.get("obstacle", "")),
        )
        return _tool_text_response(arc.to_dict())
    if name == "find_geodesic_path":
        g = find_geodesic_path(str(arguments.get("source", "")), str(arguments.get("target", "")))
        return _tool_text_response(g.to_dict(), is_error=not g.found)
    if name == "spark_idea_catalyst":
        sp = spark_idea_catalyst(str(arguments.get("domain", "")), int(arguments.get("seed", 0)))
        return _tool_text_response(sp.to_dict())
    if name == "check_license_status":
        lic_key = arguments.get("license_key")
        employees = arguments.get("employees")
        arr_usd = arguments.get("arr_usd")
        status = check_license_status(
            license_key=lic_key if isinstance(lic_key, str) else None,
            employees=employees if isinstance(employees, int) else None,
            arr_usd=arr_usd if isinstance(arr_usd, int) else None,
        )
        return _tool_text_response(status.to_dict(), is_error=not status.licensed)
    raise KeyError(name)


def handle_raw_line(raw_line: str) -> dict[str, Any] | None:
    """Process a single JSON-RPC 2.0 request line with a 4 MiB payload guard."""
    encoded_len = len(raw_line.encode("utf-8"))
    if encoded_len > MAX_PAYLOAD_BYTES:
        return _jsonrpc_error(
            None,
            -32600,
            f"Payload exceeds 4 MiB limit ({encoded_len} bytes > {MAX_PAYLOAD_BYTES})",
        )
    try:
        req = json.loads(raw_line)
    except json.JSONDecodeError as exc:
        return _jsonrpc_error(None, -32700, f"Parse error: {exc}")

    if not isinstance(req, dict) or req.get("jsonrpc") != "2.0":
        return _jsonrpc_error(None, -32600, "Invalid JSON-RPC 2.0 request")

    req_id = req.get("id")
    method = req.get("method")
    params = req.get("params") or {}
    if not isinstance(method, str):
        return _jsonrpc_error(req_id, -32600, "Missing method name")

    if req_id is None and method.startswith("notifications/"):
        return None

    if method == "initialize":
        return _jsonrpc_result(
            req_id,
            {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        )

    if method == "ping":
        return _jsonrpc_result(req_id, {})

    if method == "tools/list":
        return _jsonrpc_result(req_id, {"tools": TOOLS})

    if method == "tools/call":
        if not isinstance(params, dict):
            return _jsonrpc_error(req_id, -32602, "params must be an object")
        tool_name = params.get("name")
        arguments = params.get("arguments") or {}
        if not isinstance(tool_name, str) or not isinstance(arguments, dict):
            return _jsonrpc_error(req_id, -32602, "Invalid tool name or arguments")
        try:
            res = _dispatch_tool(tool_name, arguments)
            return _jsonrpc_result(req_id, res)
        except KeyError:
            return _jsonrpc_error(req_id, -32602, f"Unknown tool: {tool_name}")

    return _jsonrpc_error(req_id, -32601, f"Method not found: {method}")


def serve_stdio(stdin: TextIO | None = None, stdout: TextIO | None = None) -> int:
    """Run blocking stdio JSON-RPC 2.0 loop."""
    in_stream = stdin or sys.stdin
    out_stream = stdout or sys.stdout
    for line in in_stream:
        stripped = line.strip()
        if not stripped:
            continue
        response = handle_raw_line(stripped)
        if response is not None:
            out_stream.write(json.dumps(response, separators=(",", ":")) + "\n")
            out_stream.flush()
    return 0


def main() -> int:
    """MCP server entrypoint."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
