import sys
import json
import boto3
from pyspark.sql import SparkSession
from awsglue.utils import getResolvedOptions
from pyspark.sql.types import (
    StructType, StructField,
    StringType, LongType, IntegerType,
    TimestampType, DoubleType, BooleanType
)

spark = SparkSession.builder.getOrCreate()

TYPE_MAP = {
    "string": StringType(),
    "long": LongType(),
    "int": IntegerType(),
    "integer": IntegerType(),
    "timestamp": TimestampType(),
    "double": DoubleType(),
    "boolean": BooleanType(),
}

def json_to_spark_schema(schema_json: dict) -> StructType:
    return StructType([
        StructField(col["name"], TYPE_MAP[col["type"].lower()], True)
        for col in schema_json["columns"]
    ])

def load_schema_json(s3_path: str) -> dict:
    s3 = boto3.client("s3")
    bucket, key = s3_path.replace("s3://", "").split("/", 1)
    obj = s3.get_object(Bucket=bucket, Key=key)
    return json.loads(obj["Body"].read().decode("utf-8"))

def process_table_from_schema(
    schema_s3_path: str,
    raw_base_path: str,
    staged_base_path: str,
):
    schema_json = load_schema_json(schema_s3_path)

    table = schema_json["table"]
    partitions = schema_json.get("partitions", [])

    spark_schema = json_to_spark_schema(schema_json)

    input_path = f"{raw_base_path}{table}.csv.gz"
    output_path = f"{staged_base_path}{table}/"

    df = (
        spark.read
        .option("header", "true")
        .schema(spark_schema)
        .csv(input_path)
        .repartition(200)
    )

    missing = set(partitions) - set(df.columns)
    if missing:
        raise ValueError(
            f"Partition columns missing in {table}: {sorted(missing)}"
        )

    writer = df.write.mode("overwrite")

    if partitions:
        writer = writer.partitionBy(*partitions)

    writer.parquet(output_path)

if __name__ == "__main__":
    args = getResolvedOptions(sys.argv, ["schema_s3_path","raw_base_path","staged_base_path"])

    process_table_from_schema(
        schema_s3_path = args["schema_s3_path"],
        raw_base_path = args["raw_base_path"], 
        staged_base_path = args["staged_base_path"]
    )

    spark.stop()