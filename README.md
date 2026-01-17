# bloom-metrics
**Project description**: Pregnant patient analysis to uncover care gaps using ETL, dbt, and interactive data visualizations and support proactive maternal health interventions

## Prerequisites
- Access + download approval for MIMIC-IV via PhysioNet  
- An AWS S3 account + configured CLI credentials  
- Docker installed locally  


## Access & Data Storage Setup  

This project utilizes data from the MIMIC-IV database. Please request access through PhysioNet.

### Steps  
1. Create an account on PhysioNet  
2. Complete required credentialing + CITI training  
3. Request access to **MIMIC-IV v2.2** (or latest)  
4. Download the dataset locally once approved  

> **Note:** Raw data is *not* stored in this repository due to licensing restrictions.



### Upload to AWS  
After downloading locally, sync to a private bucket in your AWS account:


`aws s3 sync /path/to/mimic-iv/ s3://<your-bucket-name>/mimic-iv/raw/`


Sample Structure:

```
s3://<bucket-name>/mimic-iv/raw/core/*.csv.gz
s3://<bucket-name>/mimic-iv/raw/hosp/*.csv.gz
s3://<bucket-name>/mimic-iv/raw/icu/*.csv.gz
```

## Data Cleaning

MIMIC-IV data was divided according to file size to determine most-cost effective method of cleaning. 
> **Assumption:** local disk space not suffient to clean all data; want to minimize costs

### Small - to be cleaned up locally using Pandas

| Table                   | Size     | Type |
| ----------------------- | -------- | ---- |
| caregiver.csv.gz        | 40.6 KB  | icu  |
| d_items.csv.gz          | 57.4 KB  | icu  |
| icustays.csv.gz         | 3.2 MB   | icu  |
| d_hcpcs.csv.gz          | 417.5 KB | hosp |
| d_icd_diagnoses.csv.gz  | 855.8 KB | hosp |
| d_icd_procedures.csv.gz | 575.4 KB | hosp |
| d_labitems.csv.gz       | 12.9 KB  | hosp |
| drgcodes.csv.gz         | 9.3 MB   | hosp |
| hcpcsevents.csv.gz      | 2.1 MB   | hosp |
| omr.csv.gz              | 42.0 MB  | hosp |
| patients.csv.gz         | 2.7 MB   | hosp |
| procedures_icd.csv.gz   | 7.4 MB   | hosp |
| provider.csv.gz         | 124.3 KB | hosp |
| services.csv.gz         | 8.2 MB   | hosp |
| transfers.csv.gz        | 44.0 MB  | hosp |



### Medium - to be cleaned on AWS using t3.large EC2 instance (100 MB – 800 MB)

| Table                   | Size     | Type |
| ----------------------- | -------- | ---- |
| ingredientevents.csv.gz | 297.2 MB | icu  |
| inputevents.csv.gz      | 382.5 MB | icu  |
| emar.csv.gz             | 773.7 MB | hosp |
| emar_detail.csv.gz      | 713.5 MB | hosp |
| pharmacy.csv.gz         | 501.4 MB | hosp |
| poe.csv.gz              | 635.7 MB | hosp |
| prescriptions.csv.gz    | 578.2 MB | hosp |
| poe_detail.csv.gz       | 52.7 MB  | hosp |



### Large - to be cleaned on AWS using () EC2 insatnce ()

| Table                     | Size     | Type |
| ------------------------- | -------- | ---- |
| chartevents.csv.gz        | 3.3 GB   | icu  |
| labevents.csv.gz          | 2.4 GB   | hosp |
| datetimeevents.csv.gz     | 60.5 MB  | icu  |
| outputevents.csv.gz       | 47.0 MB  | icu  |
| procedureevents.csv.gz    | 23.0 MB  | icu  |
| microbiologyevents.csv.gz | 112.2 MB | hosp |


Invoke the cleanup scripts to create parquet files of cleaned data.

Scripts for local cleanup are located in: `/scripts/cleanup/` <br/>

Store cleaned data in: `s3://<your-bucket-name>/mimic-iv/cleaned/`

**Sample Structure:**

```
s3://<bucket>/mimic-iv/cleaned/hosp/*.parquet
s3://<bucket>/mimic-iv/cleaned/icu/*.parquet
```
