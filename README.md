🚀 Olist E-Commerce Data Engineering Pipeline
Overview
This project implements a scalable, production-style data engineering pipeline using Python and SQL to process a large, real-world e-commerce dataset.
The pipeline ingests multiple raw data sources, validates data quality, performs transformations and joins, loads analytics-ready data into a SQL database, and generates business insights using SQL queries.
The focus of this project is on ETL design, data reliability, scalability, and analytics enablement, reflecting real industry data engineering workflows.
________________________________________
🎯 Business Problem
E-commerce platforms generate large volumes of data across orders, customers, items, and payments.
Raw data is often fragmented across multiple sources and is not directly usable for analytics.
Objective of this project:
•	Build a reliable ETL pipeline for large datasets (100K+ records)
•	Validate data quality before analytics
•	Create a unified, analytics-ready dataset
•	Enable business insights using SQL
________________________________________
📊 Dataset
•	Name: Olist Brazilian E-Commerce Dataset
•	Source: Kaggle
•	Type: Real-world, multi-table transactional data
•	Scale: 100K+ records across multiple CSV files
🔗 Dataset link:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
Key tables used:
•	Orders
•	Customers
•	Order Items
•	Payments
Raw datasets are intentionally excluded from version control due to size.
________________________________________
⚙️ Key Capabilities
•	Chunk-based ingestion for large CSV files
•	Automated data quality validation (missing values, duplicates, outliers)
•	Multi-table transformation and joins
•	SQL-based analytics layer
•	SQLite database for analytics storage
•	End-to-end pipeline execution with performance tracking
________________________________________
🧠 Data Quality Validation
For each dataset, the pipeline checks:
•	Missing values per column
•	Duplicate records
•	Outliers using the IQR method
Data quality results are automatically written to a report file for inspection and auditing.
________________________________________
🏗️ Transformation Logic
•	Relevant columns are selected from each dataset
•	Order items and payments are aggregated at order level
•	Datasets are joined to form a single analytics-ready table
•	Schema is standardized for SQL analytics
This mirrors how real analytics tables are built in production systems.
________________________________________
📈 Analytics & Insights
After loading data into the SQL database, the pipeline runs analytics queries such as:
•	Order distribution by state
•	Revenue contribution by state
•	Average order value
These queries demonstrate how engineered data can directly support business decision-making.
________________________________________
📂 Outputs
The pipeline automatically generates:
•	Data Quality Report
•	Analytics Results (SQL query outputs)
•	SQLite Database containing the analytics-ready table
The SQLite database file is generated automatically during execution and is excluded from version control.
________________________________________
🛠️ Tech Stack
•	Python
•	Pandas
•	SQL
•	SQLite
•	SQLAlchemy
________________________________________
🧠 Key Learnings
•	Designing ETL pipelines for large datasets
•	Handling multi-source data ingestion
•	Validating data before analytics
•	Writing SQL for business insights
•	Building reproducible, scalable data workflows
________________________________________
👤 Author
Shubham Swarnakar
B.Tech – Computer Science (AIML)
Aspiring Data Engineer | Data Scientist
________________________________________
📜 License
This project is licensed under the MIT License.
See the LICENSE file for details.
________________________________________
⭐ This project demonstrates real-world data engineering practices with an emphasis on scalability, data quality, and analytics readiness.

