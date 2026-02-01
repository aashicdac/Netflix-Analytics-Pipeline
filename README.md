
# Netflix Analytics Pipeline (AWS ETL + Athena + Tableau)

End-to-end AWS Data Engineering project implementing an event-driven ETL pipeline for Netflix data, from ingestion to visualization.

---

## 🔥 Project Overview

This project builds a modern data lake architecture on AWS where raw Netflix data is ingested into S3, transformed using AWS Glue (Spark), cataloged via Glue Crawlers, queried using Athena, and visualized in Tableau.

The pipeline is automated using Lambda and Glue Workflows.

---

## 🏗 Architecture

RAW DATA (CSV)
↓
Amazon S3 (netflix-raw)
↓
AWS Lambda
↓
AWS Glue Workflow
↓
Glue Job 1 (Raw → Processed)
↓
Amazon S3 (netflix-processed)
↓
Glue Job 2 (Processed → Curated)
↓
Amazon S3 (netflix-curated)
↓
Glue Crawler
↓
Amazon Athena
↓
Tableau Dashboard

---

## ⚙️ Tech Stack

- AWS S3 (Data Lake)
- AWS Lambda (Workflow Trigger)
- AWS Glue (PySpark ETL Jobs)
- AWS Glue Workflow & Triggers
- AWS Glue Crawler (Metadata Catalog)
- Amazon Athena (Serverless Analytics)
- Tableau Desktop (Visualization)

---

## 📂 S3 Folder Structure

netflix-etl-pipeline1/
├── netflix-raw/
├── netflix-processed/
├── netflix-curated/
└── athena-netflix/

---

## 🔄 Pipeline Flow

1. Raw CSV uploaded to S3 (netflix-raw)
2. Lambda triggers Glue Workflow
3. Glue Job 1 cleans data and writes parquet to netflix-processed
4. Glue Job 2 aggregates analytics and writes to netflix-curated
5. Glue Crawler catalogs curated data
6. Athena queries curated tables
7. Tableau connects to Athena for dashboards

---

## 📊 KPIs Implemented

- Movies vs TV Shows
- Titles by Release Year
- Top Producing Countries
- Rating Distribution
- Genre Popularity
- Yearly Content Trends

---

## 📁 Repository Structure

Netflix-Analytics-Pipeline/
├── glue_jobs/
│   ├── netflix-glue.py
│   └── netflix-glue2.py
├── lambda/
│   └── trigger_workflow.py
├── athena_queries/
│   ├── movies_vs_tv.sql
│   ├── top_countries.sql
│   ├── ratings.sql
│   └── year_trend.sql
└── README.md

---

## 🎯 Key Learnings

- Built event-driven ETL using AWS services
- Implemented layered S3 data lake (raw / processed / curated)
- Used Spark via Glue for transformations
- Orchestrated jobs using Glue Workflow
- Queried curated datasets using Athena
- Created interactive Tableau dashboards

---

## 🧠 Interview Summary

Built a production-style AWS ETL pipeline using S3, Lambda, Glue Workflows, Athena, and Tableau to process and analyze Netflix datasets with automated orchestration and analytics dashboards.

---

## ⚠️ Note

AWS credentials are NOT included for security reasons.

---

## 📌 Author

Aashi Chahal
