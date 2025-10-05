
# lakehouse-bench
Reproducible benchmarks for columnar/lakehouse layouts on large synthetic datasets.
- **Generator (Go)**: fast Parquet writer with configurable file/row group sizes.
- **Queries (Python)**: DuckDB & Polars runners, results saved to CSV + plots.

## Quickstart
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# Generate 100M rows (~few files; adjust flags for more)
go run gen-go/cmd/gen/main.go --rows 1000000 --filesize-mb 256 --out datasets/100m
# Run queries & produce results
python queries/run_duckdb.py datasets/100m results/duckdb.csv
python queries/run_polars.py datasets/100m results/polars.csv
```

## Experiments
- file size: 64MB vs 256MB vs 1GB
- row group: 128k vs 1M
- zstd: level 1 vs 6 vs 15
- partitioning: dt vs dt+country

## Results
Results will be written to `results/*.csv` and `plots/*.png`.
