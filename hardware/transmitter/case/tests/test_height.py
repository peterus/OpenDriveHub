"""The case built fresh at both ends of its height range: it builds clean and nothing touches."""

import json

import pytest

import build
import case_params as P
import sc
from test_design import GROUPS, LIFT, pairs


@pytest.mark.parametrize("height", (44, 51))
def test_height(monkeypatch, tmp_path, height):
    monkeypatch.setattr(P, "CASE_H", height)
    script = tmp_path / "build.json"
    build.main(script)
    res = sc.run([*json.loads(script.read_text())["commands"], sc.INSPECT, LIFT,
                  {"command": "inspect.interference", "params": {"bodies": GROUPS["all"]}}])
    assert sc.problems(res[-3]) == []
    assert max(b["bbox"]["max"][2] for b in res[-3]["bodies"] if b["name"] == "profile_front") == pytest.approx(height, abs=0.05)
    assert not res[-1].get("unchecked")
    assert [p for p in pairs(res[-1]["interferences"]) if set(p) != {"V_power_button", "V_power_nut"}] == []
