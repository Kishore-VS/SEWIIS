"""
API Integration Tests
=====================
Validates all FastAPI routes, response schemas, filtering, and calculation logic.
"""

from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)


def test_root_and_health():
    res = client.get("/")
    assert res.status_code == 200
    assert res.json()["status"] == "OPERATIONAL"

    res_h = client.get("/health")
    assert res_h.status_code == 200
    assert res_h.json()["status"] == "HEALTHY"


def test_dashboard_summary():
    res = client.get("/api/v1/dashboard/summary")
    assert res.status_code == 200
    data = res.json()
    assert "total_students" in data
    assert data["total_students"] > 0
    assert "risk_distribution" in data
    assert "top_district_risk_drivers" in data


def test_list_students_and_filtering():
    res = client.get("/api/v1/students?page=1&page_size=10")
    assert res.status_code == 200
    data = res.json()
    assert data["total_count"] > 0
    assert len(data["students"]) == 10
    stu_sample = data["students"][0]
    assert "predicted_risk" in stu_sample
    assert "urgency_band" in stu_sample
    assert "top_risk_factors" in stu_sample


def test_student_detail_and_counterfactual():
    # Fetch first student ID
    res = client.get("/api/v1/students?page_size=1")
    stu_id = res.json()["students"][0]["student_id"]

    res_detail = client.get(f"/api/v1/students/{stu_id}")
    assert res_detail.status_code == 200
    detail_data = res_detail.json()
    assert detail_data["profile"]["student_id"] == stu_id

    # Test counterfactual simulation
    cf_res = client.post(
        f"/api/v1/students/{stu_id}/counterfactual",
        json={"target_attendance_rate": 0.95, "target_gpa": 85.0}
    )
    assert cf_res.status_code == 200
    cf_data = cf_res.json()
    assert "projected_risk" in cf_data
    assert "risk_reduction" in cf_data


def test_schools_list():
    res = client.get("/api/v1/schools")
    assert res.status_code == 200
    data = res.json()
    assert len(data) > 0
    assert "elevated_risk_count" in data[0]


def test_optimization_solver():
    res = client.post(
        "/api/v1/allocation/optimize",
        json={"total_budget": 30000.0}
    )
    assert res.status_code == 200
    data = res.json()
    assert "naive_strategy" in data
    assert "optimized_strategy" in data
    assert data["optimized_strategy"]["students_served"] > 0


def test_models_and_fairness():
    res_m = client.get("/api/v1/models/leaderboard")
    assert res_m.status_code == 200
    assert len(res_m.json()) >= 4

    res_f = client.get("/api/v1/fairness/report")
    assert res_f.status_code == 200
    assert "subgroup_audits" in res_f.json()
