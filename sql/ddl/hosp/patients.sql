CREATE EXTERNAL TABLE mimic_iv.hosp_patients (
  subject_id BIGINT,
  gender STRING,
  anchor_age INT,
  anchor_year INT,
  dod DATE
)
PARTITIONED BY (anchor_year_group STRING)
STORED AS PARQUET
LOCATION 's3://bre-mimic-iv-data/mimiciv/3.1/staged/hosp/patients/';