# City Service Reliability & SLA Early-Warning Platform

## Project Overview

An end-to-end Big Data Engineering project designed to collect, process and analyse NYC 311 public service requests.

The objective is to identify complaint patterns, monitor unresolved service requests and develop an early-warning system for potential service delays.

## Problem Statement

New York City receives a large number of public service requests, including:

- Noise complaints
- Illegal parking
- Heating and hot water issues
- Blocked driveways
- Unsanitary conditions

This project aims to build a data platform that transforms raw service-request data into meaningful operational insights.

## Data Source

**Dataset:** 311 Service Requests from 2020 to Present

**Provider:** NYC Open Data

**API:** https://data.cityofnewyork.us/resource/erm2-nwe9.json

**Update frequency:** Daily

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data ingestion |
| Pandas | Initial data analysis |
| Apache Kafka | Event streaming |
| Apache Spark | Distributed data processing |
| Apache Airflow | Workflow orchestration |
| AWS S3 | Cloud data storage |
| PostgreSQL | Analytical database |
| Streamlit | Dashboard |
| Docker | Containerization |
| Git & GitHub | Version control |

## Planned Architecture

NYC 311 API → Python Ingestion → Kafka → Spark → Data Lake (Bronze/Silver/Gold) → PostgreSQL → Dashboard

Apache Airflow will orchestrate the batch processing workflows.

The streaming component will simulate continuous event ingestion from available public records; the source dataset itself is updated daily rather than continuously.

## Development Progress

### Phase 1: Initial Data Ingestion — Completed

- Connected to NYC 311 public API.
- Retrieved 1,000 service-request records.
- Converted JSON responses into a Pandas DataFrame.
- Stored raw data in Parquet format.

### Phase 2: Data Inspection — Completed

- Inspected dataset dimensions.
- Identified 42 columns.
- Analysed missing values.
- Calculated missing-value percentages.
- Identified frequent complaint categories.

### Upcoming Phases

- Data cleaning and validation.
- Data transformation.
- Kafka streaming implementation.
- Spark batch and streaming processing.
- Airflow orchestration.
- AWS cloud integration.
- PostgreSQL analytical layer.
- Dashboard development.
- Testing and monitoring.

## Project Status

Currently in the initial data engineering and data quality phase.

## Disclaimer

Any SLA thresholds implemented in this project will be illustrative analytical thresholds, not official NYC government service-level commitments.