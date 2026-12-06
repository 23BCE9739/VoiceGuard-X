"""Run the sample conversations through the VoiceGuard API."""
import json
from pathlib import Path

from fastapi.testclient import TestClient
from src.main import app


def main():
    sample_file = Path(__file__).parent / "data" / "sample_conversations.json"

    with sample_file.open("r", encoding="utf-8") as file:
        conversations = json.load(file)

    with TestClient(app) as client:
        health = client.get("/health")
        assert health.status_code == 200, "Health check failed"

        response = client.post("/audit/batch", json=conversations)
        assert response.status_code == 200, response.text

        data = response.json()
        results = data["results"]

        assert data["processed"] == len(conversations)
        assert len(results) == len(conversations)

        print("\nVoiceGuard sample evaluation")
        print("-" * 55)

        for result in results:
            print(
                f'{result["conversation_id"]}: '
                f'status={result["status"]}, '
                f'risk={result["risk_level"]}, '
                f'violations={result["violation_count"]}'
            )

        assert results[0]["status"] == "clear", (
            "The safe sample should be clear"
        )
        assert all(
            result["status"] == "flagged"
            for result in results[1:]
        ), "The unsafe samples should be flagged"

        print("-" * 55)
        print(f'PASS: processed all {data["processed"]} sample conversations.')
        print("API health check and sample evaluation passed.")


if __name__ == "__main__":
    main()