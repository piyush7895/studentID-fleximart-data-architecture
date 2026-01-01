# FlexiMart Data Architecture Project

**Student Name:** Piyush Pal  
**Student ID:** [Your Student ID]  
**Email:** [pal450974@gmail.com]  
**Date:** [Submission Date]


## Project Overview

The assignment involves the design and implementation of a total data architecture solution for an e-commerce business named FlexiMart.
In the project, the raw CSV data will be processed and then imported into the relational database.
Furthermore, the analysis using NoSQL and the creation of a data warehouse supporting analytical queries are also included.

├── part1-database-etl/
│ ├── etl_pipeline.py
│ ├── schema_documentation.md
│ ├── business_queries.sql
│ └── data_quality_report.txt
│
├── part2-nosql/
│ ├── nosql_analysis.md
│ ├── mongodb_operations.js
│ └── products_catalog.json
│
├── part3-datawarehouse/
│ ├── star_schema_design.md
│ ├── warehouse_schema.sql
│ ├── warehouse_data.sql
│ └── analytics_queries.sql
│
└── README.md

## Technologies Used

- Python 3.x  
- pandas  
- mysql-connector-python  
- MySQL 8.0  
- MongoDB  
- SQL  

---

## Setup Instructions

### MySQL Database Setup

```bash
# Create transactional database
CREATE DATABASE fleximart;

# Create data warehouse database
CREATE DATABASE fleximart_dw;

Run ETL Pipeline (Part 1)
python part1-database-etl/etl_pipeline.py

Run Business Queries
mysql -u root -p fleximart < part1-database-etl/business_queries.sql

Run Data Warehouse Scripts
mysql -u root -p fleximart_dw < part3-datawarehouse/warehouse_schema.sql
mysql -u root -p fleximart_dw < part3-datawarehouse/warehouse_data.sql
mysql -u root -p fleximart_dw < part3-datawarehouse/analytics_queries.sql

MongoDB Setup
mongosh < part2-nosql/mongodb_operations.js

Key Learnings:
Acquired skills to develop an end-to-end ETL process using Python and MySQL.
Understood data cleaning, transformation, and handling of foreign keys
Understood when and how a MongoDB database should be utilized.
Gained experience in data warehousing, as well as OLAP analytics.

Challenges Faced:
Managing Inconsistent & Missing Data in CSV Files during ETL
Solutions are obtained by application of correct cleansing and validation criteria
hanlding foreign key constraints when loading data into mysql database
Solution involves the use of loading tables in the right order and using ID validation