
import sys, duckdb, pandas as pd, time, os
if len(sys.argv) < 3:
    print("usage: python run_duckdb.py <dataset_dir> <out_csv>"); sys.exit(1)
dataset, out_csv = sys.argv[1], sys.argv[2]
fn = os.path.join(dataset, "events.csv")
con = duckdb.connect(database=":memory:")
t0 = time.time()
df = con.execute(f"""
  SELECT country, SUM(CAST(watch_seconds AS DOUBLE)) AS total
  FROM read_csv_auto('{fn}', header=True)
  WHERE ts >= date_sub('day', 1, current_timestamp)
  GROUP BY country ORDER BY total DESC
""").fetchdf()
elapsed = time.time() - t0
df["engine"] = "duckdb"
df["elapsed_s"] = elapsed
pd.DataFrame(df).to_csv(out_csv, index=False)
print(f"duckdb done in {elapsed:.3f}s → {out_csv}")
