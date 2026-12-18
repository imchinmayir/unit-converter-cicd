"""Flask web server for the Unit Converter app."""

import os
from flask import Flask, jsonify, render_template, request
from converter import convert_unit

app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    """Render the Unit Converter web page."""
    return render_template("index.html")


@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint used by Docker and CI smoke tests."""
    return jsonify({"status": "ok"}), 200


@app.route("/api/convert", methods=["POST"])
def api_convert():
    """Convert a submitted value according to the requested conversion type."""
    data = request.get_json(silent=True) or {}
    value = data.get("value")
    conversion_type = data.get("type")

    try:
        result = convert_unit(value, conversion_type)
        return jsonify(result), 200
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
