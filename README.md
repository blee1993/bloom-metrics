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

## Data Structure & Description

MIMIC-IV data is divided into two modules: 

### *hosp* module
Sourced from hospital EHR records

| Table                       | Size       | Type |
|------------------------------|------------|------|
| labevents.csv.gz             | 2.4 GB     | hosp |
| emar.csv.gz                  | 773.7 MB   | hosp |
| emar_detail.csv.gz           | 713.5 MB   | hosp |
| poe.csv.gz                   | 635.7 MB   | hosp |
| prescriptions.csv.gz         | 578.2 MB   | hosp |
| pharmacy.csv.gz              | 501.4 MB   | hosp |
| microbiologyevents.csv.gz    | 112.2 MB   | hosp |
| poe_detail.csv.gz            | 52.7 MB    | hosp |
| transfers.csv.gz             | 44.0 MB    | hosp |
| omr.csv.gz                   | 42.0 MB    | hosp |
| services.csv.gz              | 8.2 MB     | hosp |
| procedures_icd.csv.gz        | 7.4 MB     | hosp |
| drgcodes.csv.gz              | 9.3 MB     | hosp |
| patients.csv.gz              | 2.7 MB     | hosp |
| hcpcsevents.csv.gz           | 2.1 MB     | hosp |
| d_icd_diagnoses.csv.gz       | 855.8 KB   | hosp |
| d_icd_procedures.csv.gz      | 575.4 KB   | hosp |
| provider.csv.gz              | 124.3 KB   | hosp |
| d_hcpcs.csv.gz               | 417.5 KB   | hosp |
| d_labitems.csv.gz            | 12.9 KB    | hosp |


### *icu* module

| Table                   | Size       | Type |
|-------------------------|------------|------|
| chartevents.csv.gz      | 3.3 GB     | icu  |
| inputevents.csv.gz      | 382.5 MB   | icu  |
| ingredientevents.csv.gz | 297.2 MB   | icu  |
| datetimeevents.csv.gz   | 60.5 MB    | icu  |
| outputevents.csv.gz     | 47.0 MB    | icu  |
| procedureevents.csv.gz  | 23.0 MB    | icu  |
| icustays.csv.gz         | 3.2 MB     | icu  |
| d_items.csv.gz          | 57.4 KB    | icu  |
| caregiver.csv.gz        | 40.6 KB    | icu  |

[*Add extra column with brief description*]

## Generate parquet files with AWS Glue 

MIMIC-IV schemas are located in `schemas/` which correspond to tables in the `hosp` and `icu` modules. <br/>

Copy the schemas and glue script to your aws bucket. 
For example: 

'make copy SCHEMAS=s3://<your-bucket-name>/schemas/ GLUE=s3://<your-bucket-name>/glue/'

Invoke the AWS Glue scripts to create parquet files of cleaned data. <br/>

[*Add command*]

Cleaned data is stored in: `s3://<your-bucket-name>/mimic-iv/staged/`

> **Note:** [*Add note about costs.*]

**Sample Structure:**

```
s3://<bucket>/mimic-iv/staged/hosp/*.parquet
s3://<bucket>/mimic-iv/staged/icu/*.parquet
```
