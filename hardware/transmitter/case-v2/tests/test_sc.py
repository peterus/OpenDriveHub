import sc


def test_same_design_ignores_only_rounding():
    a = {"params": [{"name": "W", "value": 250.0}], "n": 3}
    assert sc.differences(a, {"params": [{"name": "W", "value": 250.0 + 1e-9}], "n": 3}) == []
    assert len(sc.differences(a, {"params": [{"name": "W", "value": 250.1}], "n": 3})) == 1
    assert len(sc.differences(a, {"params": [{"name": "D", "value": 250.0}], "n": 3})) == 1
    assert sc.differences(a, {"params": [], "n": 3}) and sc.differences(a, {"n": 3})
