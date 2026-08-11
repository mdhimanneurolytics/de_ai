# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {}
# META }

# CELL ********************

from pyspark.sql.functions import sequence, explode, col, date_format, expr

# Parameters
start_date = "2025-01-01"
end_date = "2026-12-31"

# Create a continuous date range
_dates = (
    spark.sql(
        f"""
        SELECT sequence(
            to_date('{start_date}'),
            to_date('{end_date}'),
            interval 1 day
        ) AS date_seq
        """
    )
    .select(explode(col("date_seq")).alias("date"))
)

# Build the Date_df dataframe
Date_df = (
    _dates
    # Month name (e.g. 'January')
    .withColumn("months", date_format(col("date"), "MMMM"))
    # Fiscal period as MMyyyy (e.g. 022026 for February 2026)
    .withColumn("fiscal_period", date_format(col("date"), "MMyyyy"))
    # Row-level UUID
    .withColumn("UUID", expr("uuid()"))
)

# Preview the result
display(Date_df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
