# src/loaders/snowflake.py

# Simulates loading data into Snowflake by saving it as a CSV
class SnowflakeLoader:

    def save_dataframe(self, df, path):
        # Save the DataFrame to the specified file
        df.to_csv(path, index=False)

        # Display the number of rows saved
        print(
            f"Saved {len(df)} rows -> {path}"
        )