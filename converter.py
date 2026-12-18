"""Pure unit conversion functions kept separate from Flask for easy unit testing."""

import math

KM_TO_MILES_FACTOR = 0.621371


def celsius_to_fahrenheit(celsius):
    """Convert temperature from Celsius to Fahrenheit."""
    return (celsius * 9.0 / 5.0) + 32.0


def fahrenheit_to_celsius(fahrenheit):
    """Convert temperature from Fahrenheit to Celsius."""
    return (fahrenheit - 32.0) * 5.0 / 9.0


def km_to_miles(km):
    """Convert distance from kilometers to miles (non-negative)."""
    if km < 0:
        raise ValueError("Distance in kilometers cannot be negative.")
    return km * KM_TO_MILES_FACTOR


def miles_to_km(miles):
    """Convert distance from miles to kilometers (non-negative)."""
    if miles < 0:
        raise ValueError("Distance in miles cannot be negative.")
    return miles / KM_TO_MILES_FACTOR


CONVERTERS = {
    "c_to_f": (celsius_to_fahrenheit, "°F"),
    "f_to_c": (fahrenheit_to_celsius, "°C"),
    "km_to_miles": (km_to_miles, "miles"),
    "miles_to_km": (miles_to_km, "km"),
}


def convert_unit(value, conversion_type):
    """Validate input, run the requested conversion, and return a result dict."""
    if isinstance(value, bool):
        raise ValueError("Please enter a valid number.")
    try:
        numeric_value = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("Please enter a valid number.") from exc

    if not math.isfinite(numeric_value):
        raise ValueError("Please enter a finite number.")

    if conversion_type not in CONVERTERS:
        raise ValueError(f"Unsupported conversion type: {conversion_type}")

    fn, unit_label = CONVERTERS[conversion_type]
    converted = round(fn(numeric_value), 4)
    return {
        "input": numeric_value,
        "conversion": conversion_type,
        "result": converted,
        "unit": unit_label,
    }
