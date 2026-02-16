import pytest
from unittest.mock import patch

# インポート時の実行を防ぐために patch 内で import する
with patch("google.cloud.logging.Client"), \
     patch("common.logger.setup_app_logging"):
    from services.test01.main import app
    from fastapi.testclient import TestClient

client = TestClient(app)

def test_healthz():
    """/healthz が 'OK' を返すか確認"""
    response = client.get("/healthz")
    assert response.status_code == 200
    # FastAPIの return "OK" は JSON形式の "OK" になるため
    assert response.json() == "OK"

def test_get_data():
    """/getdata が正しい構造のJSONを返すか確認"""
    response = client.get("/getdata")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert "environment" in data
    assert data["message"] == "Hello with Modular Logging!"

def test_post_data_success():
    """/postdata に正しいJSONを送った時の挙動を確認"""
    test_payload = {"key": "value"}
    response = client.post("/postdata", json=test_payload)
    assert response.status_code == 200
    assert response.json()["your_data"] == test_payload

def test_post_data_invalid_json():
    """/postdata に不正なデータを送った時のエラーハンドリングを確認"""
    # json引数ではなく content を使うことで不正な形式をシミュレート
    response = client.post("/postdata", content="invalid-json-format")
    assert response.status_code == 400
    assert response.json()["error"] == "Invalid JSON"
