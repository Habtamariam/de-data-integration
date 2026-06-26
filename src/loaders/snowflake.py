# src/loaders/snowflake.py

class SnowflakeLoader:

    def save_dataframe(self, df, path):
        df.to_csv(path, index=False)

        print(
            f"Saved {len(df)} rows -> {path}"
        )