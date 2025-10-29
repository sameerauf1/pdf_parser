import json
from pathlib import Path

def test_controls_json_exists_and_not_empty():
    path = Path(__file__).parent.parent / "controls.json"
    assert path.exists(), "controls.json should exist after running extract_controls.py"
    data = json.loads(path.read_text())
    assert isinstance(data, list) and len(data) >= 1, "controls.json should contain at least one control dict"
    assert "control_id" in data[0] and "text" in data[0]
