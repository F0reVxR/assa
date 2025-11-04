import pandas as pd
import pyarrow.parquet

df = pd.read.parquet('titanic.parquet')
df.to_csv('titanic.csv')