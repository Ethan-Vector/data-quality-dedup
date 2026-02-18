from __future__ import annotations

import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from data_quality_dedup.models import Record
from data_quality_dedup.pipeline import build_report, run_pipeline


class DataQualityHandler(BaseHTTPRequestHandler):
    def _send_json(self, status: int, payload: dict[str, object]) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/health":
            self._send_json(HTTPStatus.OK, {"status": "ok"})
            return
        self._send_json(HTTPStatus.NOT_FOUND, {"error": "not found"})

    def do_POST(self) -> None:  # noqa: N802
        if self.path != "/process":
            self._send_json(HTTPStatus.NOT_FOUND, {"error": "not found"})
            return

        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length)
        try:
            payload = json.loads(raw.decode("utf-8"))
            records_payload = payload.get("records", [])
            records = [
                Record(record_id=str(item["id"]), text=str(item["text"]), source=str(item["source"]))
                for item in records_payload
            ]
            result = run_pipeline(
                records=records,
                duplicate_similarity=float(payload.get("duplicate_similarity", 0.9)),
                contamination_threshold=float(payload.get("contamination_threshold", 0.34)),
                toxicity_threshold=float(payload.get("toxicity_threshold", 0.75)),
            )
        except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
            return

        self._send_json(HTTPStatus.OK, build_report(result))


def run_server(host: str, port: int) -> None:
    server = ThreadingHTTPServer((host, port), DataQualityHandler)
    try:
        server.serve_forever()
    finally:
        server.server_close()
