import pandas as pd

def extract_large_csv(file_path, chunksize=50000):
    print(f"📥 Extracting {file_path} in chunks...")
    chunks = pd.read_csv(file_path, chunksize=chunksize)
    df = pd.concat(chunks, ignore_index=True)
    print(f"✔ Loaded {df.shape[0]} rows")
    return df
