
import sys, polars as pl, time, pandas as pd, os
if len(sys.argv) < 3:
    print("usage: python run_polars.py <dataset_dir> <out_csv>"); exit(1)
dataset, out_csv = sys.argv[1], sys.argv[2]
fn = os.path.join(dataset, "events.csv")
t0 = time.time()
df = (pl.read_csv(fn)
        .filter(pl.col("ts").str.len_chars() > 0)  # simple filter
        .with_columns(pl.col("watch_seconds").cast(pl.Float64))
        .groupby("country").agg(pl.col("watch_seconds").sum().alias("total"))
        .sort("total", descending=True)
     )
elapsed = time.time() - t0
pdf = df.to_pandas()
pdf["engine"] = "polars"
pdf["elapsed_s"] = elapsed
pd.DataFrame(pdf).to_csv(out_csv, index=False)
print(f"polars done in {elapsed:.3f}s → {out_csv}")
