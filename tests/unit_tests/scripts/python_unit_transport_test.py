"""Keep real Thrift transport suites enabled in the Python unit-test job."""

from pathlib import Path

import yaml


def test_python_unit_workflow_installs_transport_extras() -> None:
    """Install both optional drivers before pytest can skip their test files."""
    root = Path(__file__).resolve().parents[3]
    workflow = yaml.safe_load(
        (root / ".github/workflows/superset-python-unittest.yml").read_text()
    )
    steps = workflow["jobs"]["unit-tests"]["steps"]
    test_index = next(
        index
        for index, step in enumerate(steps)
        if step.get("name") == "Python unit tests"
    )
    assert any(
        'uv pip install --system -e ".[hive,impala]"' in step.get("run", "")
        and "if" not in step
        for step in steps[:test_index]
    )
