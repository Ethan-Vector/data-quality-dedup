from __future__ import annotations

import argparse
import json
import logging
from pathlib import Path

from data_quality_dedup.api import run_server
from data_quality_dedup.io_utils import load_records, write_json
from data_quality_dedup.logger import configure_logger
from data_quality_dedup.pipeline import build_report, run_pipeline

logger = logging.getLogger("dqdedup")


def _load_thresholds(config_path: Path) -> dict[str, float]:
    payload = json.loads(config_path.read_text(encoding="utf-8"))
    return {
        "duplicate_similarity": float(payload.get("duplicate_similarity", 0.9)),
        "contamination_threshold": float(payload.get("contamination_threshold", 0.34)),
        "toxicity_threshold": float(payload.get("toxicity_threshold", 0.75)),
    }


def cmd_run(args: argparse.Namespace) -> int:
    configure_logger()
    thresholds = _load_thresholds(Path(args.config))
    logger.info("starting pipeline")

    records = load_records(Path(args.input))
    result = run_pipeline(records=records, **thresholds)
    summary = build_report(result)

    write_json(
        Path(args.output),
        [
            {
                "id": rec.record_id,
                "text": rec.text,
                "source": rec.source,
                **rec.metadata,
            }
            for rec in result.kept
        ],
    )
    write_json(Path(args.report), summary)
    print(f"Wrote {len(result.kept)} cleaned records to {args.output}")
    print(f"Wrote summary report to {args.report}")
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    payload = json.loads(Path(args.file).read_text(encoding="utf-8"))
    lines = [
        "# Data Quality Report",
        "",
        f"- Kept: {payload['kept']}",
        f"- Removed duplicates: {payload['removed_duplicates']}",
        f"- Removed contaminated: {payload['removed_contaminated']}",
        f"- Removed toxic: {payload['removed_toxic']}",
        f"- Kept IDs: {', '.join(payload['kept_records']) if payload['kept_records'] else '(none)'}",
    ]
    print("\n".join(lines))
    return 0


def cmd_serve(args: argparse.Namespace) -> int:
    configure_logger()
    run_server(args.host, args.port)
    return 0


def cmd_validate_config(args: argparse.Namespace) -> int:
    thresholds = _load_thresholds(Path(args.config))
    for key, value in thresholds.items():
        if not 0 <= value <= 1:
            raise ValueError(f"{key} must be between 0 and 1")
    print("Configuration is valid")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="dqdedup", description="Data quality pipeline CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run", help="Run pipeline")
    run_parser.add_argument("--input", required=True)
    run_parser.add_argument("--output", default="output/cleaned.json")
    run_parser.add_argument("--report", default="output/report.json")
    run_parser.add_argument("--config", default="configs/default.json")
    run_parser.set_defaults(func=cmd_run)

    report_parser = subparsers.add_parser("report", help="Render markdown report")
    report_parser.add_argument("--file", default="output/report.json")
    report_parser.set_defaults(func=cmd_report)

    serve_parser = subparsers.add_parser("serve", help="Start local API server")
    serve_parser.add_argument("--host", default="127.0.0.1")
    serve_parser.add_argument("--port", type=int, default=8000)
    serve_parser.set_defaults(func=cmd_serve)

    validate_parser = subparsers.add_parser("validate-config", help="Validate configuration")
    validate_parser.add_argument("--config", default="configs/default.json")
    validate_parser.set_defaults(func=cmd_validate_config)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
