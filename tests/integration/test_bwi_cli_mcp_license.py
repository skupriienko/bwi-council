"""Integration tests for CLI, MCP 2026-07-28 stdio server, and offline license guard."""

from __future__ import annotations

import datetime as dt
import io
import json
from pathlib import Path

from bwi_council_compass_alchemy.cli import main as cli_main
from bwi_council_compass_alchemy.license_guard import check_license_status, create_license_key
from bwi_council_compass_alchemy.mcp_server import MCP_PROTOCOL_VERSION, serve_stdio


def test_integration_cli_end_to_end() -> None:
    assert cli_main(["council", "--dilemma", "Migrate to Rust core"]) == 0
    assert (
        cli_main(
            [
                "compass",
                "--speed",
                "0.8",
                "--rigor",
                "0.9",
                "--autonomy",
                "0.7",
                "--safety",
                "0.9",
            ]
        )
        == 0
    )
    assert cli_main(["alchemy", "--hero", "Team", "--obstacle", "Latency"]) == 0
    assert cli_main(["geodesic", "--source", "biology", "--target", "consensus"]) == 0
    assert cli_main(["catalyst", "--domain", "caching", "--seed", "3"]) == 0


def test_integration_mcp_stdio_2026_07_28() -> None:
    requests = [
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {"protocolVersion": MCP_PROTOCOL_VERSION},
        },
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "ping"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "run_inner_council",
                "arguments": {"dilemma": "Automate release verification"},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {
                "name": "find_geodesic_path",
                "arguments": {"source": "biology", "target": "distributed_systems"},
            },
        },
    ]
    stdin_buf = io.StringIO("\n".join(json.dumps(r) for r in requests) + "\n")
    stdout_buf = io.StringIO()
    assert serve_stdio(stdin=stdin_buf, stdout=stdout_buf) == 0

    lines = [json.loads(line) for line in stdout_buf.getvalue().splitlines() if line.strip()]
    assert len(lines) == 5
    assert lines[0]["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION
    assert len(lines[2]["result"]["tools"]) >= 4
    assert json.loads(lines[3]["result"]["content"][0]["text"])["consensus_stance"] == "proceed"
    assert json.loads(lines[4]["result"]["content"][0]["text"])["found"] is True


def test_integration_offline_hmac_license_guard(tmp_path: Path) -> None:
    comm = check_license_status(employees=15, arr_usd=100_000, license_path=tmp_path / "no.key")
    assert comm.licensed is True
    assert comm.tier == "community"

    req_ent = check_license_status(
        employees=250, arr_usd=100_000, license_path=tmp_path / "no.key"
    )
    assert req_ent.licensed is False
    assert req_ent.tier == "enterprise_required"

    key = create_license_key("Studio Lab", "2028-12-31", seats=250)
    lic_file = tmp_path / "license.key"
    lic_file.write_text(key, encoding="utf-8")
    ent = check_license_status(
        license_path=lic_file, employees=250, arr_usd=15_000_000, today=dt.date(2026, 6, 1)
    )
    assert ent.licensed is True
    assert ent.tier == "enterprise"
