import pytest
from src.main import calculate_sprint_burn_down, calculate_defect_yield, calculate_ddr, demo

def test_calculate_sprint_burn_down():
    assert calculate_sprint_burn_down(100, 30) == 70

def test_calculate_defect_yield():
    assert calculate_defect_yield(5, 100) == pytest.approx(0.05)

def test_calculate_ddr():
    assert calculate_ddr(5, 100) == pytest.approx(0.05)

def test_demo():
    result = demo()
    assert result["sprint_burn_down"] == 70
    assert result["defect_yield"] == pytest.approx(0.05)
    assert result["ddr"] == pytest.approx(0.05)
