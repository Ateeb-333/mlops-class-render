"""Check the deployed FastAPI routes with the bundled synthetic input."""
import argparse
import json
from pathlib import Path
import requests


def fetch(base_url, path, data=None):
    url = base_url + path
    response = requests.get(url, timeout=120) if data is None else requests.post(url, json=data, timeout=120)
    response.raise_for_status()
    if response.status_code != 200:
        raise ValueError(f"{path} returned HTTP {response.status_code}")
    print(f"HTTP {response.status_code} {response.url}", flush=True)
    return response.content


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base_url", help="Service URL without /docs or /predict")
    base_url = parser.parse_args().base_url.rstrip("/")
    sample = json.loads(Path(__file__).with_name("sample.json").read_text())

    try:
        if json.loads(fetch(base_url, "/health")) != {"status": "ok"}:
            raise ValueError("Unexpected health response")
        if b"SwaggerUIBundle" not in fetch(base_url, "/docs"):
            raise ValueError("Swagger UI HTML was missing")
        schema = json.loads(fetch(base_url, "/openapi.json"))
        if "post" not in schema.get("paths", {}).get("/predict", {}):
            raise ValueError("OpenAPI schema has no POST /predict")
        prediction = json.loads(fetch(base_url, "/predict", sample))
        if (
            prediction.get("label") not in {"benign", "malignant"}
            or not 0 <= prediction.get("malignant_probability", -1) <= 1
            or not 0 <= prediction.get("threshold", -1) <= 1
            or not prediction.get("model_version")
        ):
            raise ValueError(f"Unexpected prediction response: {prediction}")
        print(json.dumps(prediction, indent=2))
    except (requests.RequestException, OSError, ValueError, TypeError) as exc:
        parser.exit(1, f"Verification failed: {exc}\n")


if __name__ == "__main__":
    main()
