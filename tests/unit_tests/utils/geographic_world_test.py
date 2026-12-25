
import ast
import re
from pathlib import Path

from superset.utils.geographic_world import WORLD_BOUNDARY_IDS


def test_world_boundary_ids_match_frontend_snapshot() -> None:
    """Keep backend boundaries aligned with the topology-checked frontend set."""
    frontend = (
        Path(__file__).resolve().parents[3]
        / "superset-frontend/plugins/plugin-chart-world-map/src/worldGeometry.ts"
    ).read_text(encoding="utf-8")
    snapshot = re.search(
        r"export const WORLD_BOUNDARY_IDS = new Set\((\[.*?\])\);",
        frontend,
        re.DOTALL,
    )
    assert snapshot is not None
    assert set(ast.literal_eval(snapshot.group(1))) == WORLD_BOUNDARY_IDS
