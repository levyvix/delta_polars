import polars as pl
from pathlib import Path

data_files = list(Path("data").glob("data_*.json"))
df = pl.concat([pl.read_json(str(f)) for f in data_files])

print(df)


df.write_delta("delta_json", mode="overwrite")
