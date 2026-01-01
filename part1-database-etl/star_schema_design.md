Section 1: Schema Overview

FACT TABLE: fact_sales

Purpose:
It holds data about sales transaction activity to a level of detail.

Grain:
One line contains information on one product sold within one order.

Business Process:
Sales transaction executed by customers.

Measures (Facts):
quantity_sold: Number of units sold
unit_price: Unit price at the time of sale
discount_amount: Discount on the product
total_amount: Total amount after discounting
Foreign Keys:
This date_key → dim_date product_key → dim_product customer_key → dim_customer

Dimension Table: dim_date

PURPOSE:
Used for time-series analysis like sales per month or per year.

Characteristics:
date_key (PK): date key in YYYYMMDD format
full_date: Actual date
day_of_week: Monday, Tuesday,
month: Month number (1–12)
month_name: January, February,.
quarter: Q1, Q2, Q3
year: Year (2023, 2024)

is_weekend :

TABLEození
    DIMENSION

Purpose:
It holds information regarding products.

Attributes:
product_key (PK): Surrogate Key
product_name: Name of the product
category: Product category
brand: Brand Name
price: Product price

DIMENSION TABLE: dim_date

Purpose:
Holds client information.

Attributes:
customer_key (PK): Surrogate key
customer_name: Full name of customer
email: Customer email
city: Customer city
registration_date: Date of registration

Section 2: Design Decisions (Why This Design)

For the star schema, the transact item level of detail is used because it is the highest form of sales detail and, as such, is the most accurate for analyzing sales and behavior.

Surrogate keys are favored over natural keys because they are more efficient in performance, do not rely on source system keys, and result in faster and easier joins in the data warehouse.

This allows drill-down analysis (year to month to day) and roll-up analysis (day to month to year) based on the date dimension. Correspondingly, they can drill down from the category to the product level or the city to customer levels.

In summary, this star schema design is simple, scalable, and optimized.


Section 3: Sample Data Flow
Source Transaction (OLTP System)

Order #101
Customer: John Doe
Product: Laptop
Quantity: 2
Unit Price: 50000
Order Date: 2024-01-15

Data Warehouse Representation

fact_sales

date_key: 20240115  
product_key: 5  
customer_key: 12  
quantity_sold: 2  
unit_price: 50000  
total_amount: 100000


dim_date

date_key: 20240115  
full_date: 2024-01-15  
month: 1  
quarter: Q1  
year: 2024


dim_product

product_key: 5  
product_name: Laptop  
category: Electronics


dim_customer

customer_key: 12  
customer_name: John Doe  
city: Mumbai