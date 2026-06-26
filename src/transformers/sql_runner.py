class SQLRunner:
    """
    Executes SQL scripts.

    In production this class would execute SQL against Snowflake.
    For this assignment it simply reads SQL files.
    """

    @staticmethod
    def run(sql_file):
        with open(sql_file, "r") as f:
            sql = f.read()

        print(f"Executing SQL: {sql_file}")
        return sql