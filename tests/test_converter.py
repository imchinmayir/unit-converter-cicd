"""Unit and endpoint tests for the Unit Converter app."""

import pytest
from app import app
from converter import (
    celsius_to_fahrenheit,
    convert_unit,
    fahrenheit_to_celsius,
    km_to_miles,
    miles_to_km,
)


@pytest.fixture
def client():
    """Provide a Flask test client."""
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_celsius_to_fahrenheit_freezing():
    assert celsius_to_fahrenheit(0) == 32.0


def test_celsius_to_fahrenheit_boiling():
    assert celsius_to_fahrenheit(100) == 212.0


def test_fahrenheit_to_celsius_freezing():
    assert fahrenheit_to_celsius(32) == 0.0


def test_fahrenheit_to_celsius_body_temp():
    assert fahrenheit_to_celsius(98.6) == pytest.approx(37.0, rel=1e-3)


def test_km_to_miles():
    assert km_to_miles(10) == pytest.approx(6.21371, rel=1e-5)


def test_miles_to_km():
    assert miles_to_km(5) == pytest.approx(8.04672, rel=1e-4)


def test_negative_distance_raises_error():
    with pytest.raises(ValueError, match="negative"):
        km_to_miles(-5)
    with pytest.raises(ValueError, match="negative"):
        miles_to_km(-1)


def test_invalid_conversion_type_raises_error():
    with pytest.raises(ValueError, match="Unsupported"):
        convert_unit(10, "liters_to_gallons")


def test_invalid_non_numeric_input_raises_error():
    with pytest.raises(ValueError, match="valid number"):
        convert_unit("abc", "c_to_f")
    with pytest.raises(ValueError, match="valid number"):
        convert_unit(True, "c_to_f")


def test_convert_unit_rounding_and_label():
    res = convert_unit("25", "c_to_f")
    assert res == {
        "input": 25.0,
        "conversion": "c_to_f",
        "result": 77.0,
        "unit": "°F",
    }


def test_home_page_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Unit Converter" in response.data
    assert b"Convert" in response.data


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_api_convert_endpoint(client):
    ok_res = client.post("/api/convert", json={"value": 0, "type": "c_to_f"})
    assert ok_res.status_code == 200
    assert ok_res.get_json()["result"] == 32.0

    bad_res = client.post("/api/convert", json={"value": -10, "type": "km_to_miles"})
    assert bad_res.status_code == 400
    assert "error" in bad_res.get_json()
