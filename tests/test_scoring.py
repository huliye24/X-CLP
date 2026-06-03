from xclp.scoring import compute_l_code, classify_score, score_from_config


def test_compute_l_code():
    assert compute_l_code(100, 100, 100, 100) == 100.0
    assert compute_l_code(80, 80, 80, 80) == 40.96


def test_classify_score():
    assert classify_score(10) == ("Fragile", "REJECT")
    assert classify_score(20) == ("Script", "EXPERIMENTAL")
    assert classify_score(30) == ("Script", "EXPERIMENTAL")
    assert classify_score(40) == ("Module", "HOLD")
    assert classify_score(50) == ("Module", "HOLD")
    assert classify_score(60) == ("NEM-ready", "ADOPT")
    assert classify_score(70) == ("NEM-ready", "ADOPT")
    assert classify_score(80) == ("Ecosystem-ready", "CORE")
    assert classify_score(90) == ("Ecosystem-ready", "CORE")


def test_score_from_config():
    result = score_from_config({
        "project_name": "demo",
        "scores": {
            "R_speed": 80,
            "S_structure": 70,
            "M_maintainability": 60,
            "E_evolvability": 50,
        },
    })
    assert result.project_name == "demo"
    assert result.L_code == 16.8
    assert result.gate == "REJECT"
