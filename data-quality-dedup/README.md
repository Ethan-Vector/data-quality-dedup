# data-quality-dedup

A local-first data quality pipeline for text datasets. It cleans and normalizes records, removes near-duplicates, blocks contamination signals (test-set/benchmark leakage), and filters toxic content before data is promoted downstream.

## Problem It Solves
Training and evaluation datasets often include duplicate rows, benchmark leakage, and abusive text. This project provides a reproducible pipeline and report to enforce quality gates before data ingestion.

## Architecture

```text
input JSON -> cleaner/normalizer -> dedup engine -> contamination check -> toxicity filter -> outputs + report
                     |                                                                |
                     +------------------------- CLI/API orchestration -----------------+
```

## Quickstart

```bash
git clone <your-repo-url>
cd data-quality-dedup
make install
make run
PYTHONPATH=src .venv/bin/python -m data_quality_dedup.cli report --file output/report.json
```

Run API server:

```bash
PYTHONPATH=src .venv/bin/python -m data_quality_dedup.cli serve --host 127.0.0.1 --port 8000
curl -s http://127.0.0.1:8000/health
```

## Configuration
Copy environment template and adjust thresholds:

```bash
cp .env.example .env
```

Primary runtime thresholds are in `configs/default.json`:
- `duplicate_similarity`: similarity score for dedup.
- `contamination_threshold`: cutoff for contamination score.
- `toxicity_threshold`: cutoff for toxicity score.

## Usage Examples
Pipeline run with explicit files:

```bash
PYTHONPATH=src .venv/bin/python -m data_quality_dedup.cli run \
  --input examples/sample_records.json \
  --output output/cleaned.json \
  --report output/report.json \
  --config configs/default.json
```

Validate configuration:

```bash
PYTHONPATH=src .venv/bin/python -m data_quality_dedup.cli validate-config --config configs/default.json
```

Repository sanity checks:

```bash
bash scripts/validate.sh
```

## Testing

```bash
make lint
make test
```

## Troubleshooting
- `ModuleNotFoundError`: run `make install` or prefix commands with `PYTHONPATH=src`.
- Empty cleaned output: thresholds may be too strict; tune `configs/default.json`.
- API unavailable: verify no process is using port `8000`, or set another port in `serve`.

## Sample Data
- `examples/sample_records.json` contains duplicates, contamination keywords, and toxic text for deterministic testing.

## License
MIT (`LICENSE`).
