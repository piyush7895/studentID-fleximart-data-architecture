import pandas as pd                             # Pandas to read .csv files

customers_df = pd.read_csv("data/customers_raw.csv")   
print(customers_df.head(5))
print(customers_df.shape)                                 # counts of row and columns

products_df = pd.read_csv("data/products_raw.csv")
print(products_df.head(5))
print(products_df.shape) 

sales_df = pd.read_csv("data/sales_raw.csv") 
print(sales_df.head(5))
print(sales_df.shape) 

# Customers Data Transform

print(customers_df.columns)

# Remove duplicate emails in customers
before_dup = len(customers_df)
customers_df = customers_df.drop_duplicates(subset="email")

after_dup = len(customers_df)
print("Duplicates removed:", before_dup - after_dup)

# Standardize phone number
def clean_phone(phone):
    if pd.isna(phone):                                                  # If the phone is missing
        return None
    
    phone = str(phone)                                                  # Making the phone string
    digits = "".join(ch for ch in phone if ch.isdigit())                # Only digits are coming out
    if len(digits) >= 10:                                               # India rule: last 10 digits
        digits = digits[-10:]
        return "91+" + digits 
    else:
        return None
    
    customers_df["phone"] = customers_df["phone"].apply(clean_phone)

# Clean Registration data
customers_df["registration_date"] = pd.to_datetime(customers_df["registration_date"],dayfirst=True,  errors = "coerce" )   

# Product Data Transform 

print(products_df.columns)

# handle duplicate product
products_df = products_df.drop_duplicates(subset=["product_name", "category"])     # Removing duplicate products with the same product name and category

# handle missing price 
products_df = products_df.dropna(subset= ["price"])                                # Dropping products with missing prices

# standardize category
products_df["category"] = products_df["category"].str.strip().str.title()          # Making the category clean and consistent

# handling stock missing values
products_df["stock_quantity"] = products_df["stock_quantity"].fillna(0)            # Filling missing stock with 0

# check datatypea
products_df["price"] = products_df["price"].astype(float)
products_df["stock_quantity"] = products_df["stock_quantity"].astype(int)

# final check
print(products_df.head(5))
print(products_df.isnull().sum())

# Sales Data Transform

print(sales_df.columns)

# remove duplicates
sales_df = sales_df.drop_duplicates(subset= ["customer_id", "product_id", "transaction_date"])    # Removing duplicate sales with same customer, same product, same date

# handling missing values in customer_id, product_id
sales_df = sales_df.dropna(subset= ["customer_id", "product_id"])         # Dropping sales where customers or products are missing

# Standardize date format
sales_df["transaction_date"] = pd.to_datetime(sales_df["transaction_date"], dayfirst= True, errors = "coerce")    # Converting inconsistent dates to yyyyy-mm-dd format

# invaild dates drop
sales_df = sales_df.dropna(subset= ["transaction_date"])    # Deleting records whose date could not be parsed

# quantity and amount check
sales_df['quantity'] = sales_df['quantity'].astype(int)
sales_df["unit_price"] = sales_df["unit_price"].astype(float)

# Load Start

# MYSQL DATABASE CONNECTION
import mysql.connector                                 # MySQL database connection library

# Create connection to MySQL database
conn = mysql.connector.connect(
    host="localhost",                                  # MySQL server (mostly localhost)
    user="root",                                       # Your MySQL username
    password="Piyush@7895",                            # Your MySQL password
    database="fleximart"                               # Database name
)

# Create cursor object to execute SQL queries
cursor = conn.cursor()

print("MySQL connected successfully!")

# LOAD CUSTOMERS DATA INTO MYSQL
for index, row in customers_df.iterrows():
    try:
        cursor.execute(
            """
            INSERT INTO customers
            (first_name, last_name, email, phone, city, registration_date)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (
                row["first_name"],        # Customer first name
                row["last_name"],         # Customer last name
                row["email"],             # Customer email (must be unique)
                row["phone"],             # Customer phone
                row["city"],              # Customer city
                row["registration_date"]  # Registration date
            )
        )
    except Exception as e:
        print("Error inserting row:", e)
        print(row)
        break   # Stop on first error

conn.commit()
print("Customers data inserted successfully!")

# Product Load 

# LOAD PRODUCTS DATA INTO MYSQL

for index, row in products_df.iterrows():
    try:
        cursor.execute(
            """
            INSERT INTO products
            (product_name, category, price, stock_quantity)
            VALUES (%s, %s, %s, %s)
            """,
            (
                row["product_name"],      # Product name
                row["category"],          # Product category
                row["price"],             # Product price
                row["stock_quantity"]     # Available stock
            )
        )
    except Exception as e:
        print("Error inserting product:", e)
        print(row)
        break  # Stop on first error

conn.commit()  # Save all product records
print("Products data inserted successfully!")

# LOAD ORDERS DATA INTO MYSQL
for index, row in sales_df.iterrows():
    try:
        cursor.execute(
            """
            INSERT INTO orders (customer_id, order_date, total_amount, status)
            VALUES (%s, %s, %s, %s)
            """,
            (
                int(row["customer_id"]),                          # FK → customers table
                row["transaction_date"],                          # Order date
                float(row["quantity"]) * float(row["unit_price"]),# Total amount
                row["status"]                                     # Order status
            )
        )
    except Exception as e:
        print("Error inserting order:", e)
        print(row)
        break

conn.commit()
print("Orders data inserted successfully!")  

# LOAD ORDER ITEMS DATA INTO MYSQL
for index, row in sales_df.iterrows():
    try:
        # Get latest order_id
        cursor.execute("SELECT MAX(order_id) FROM orders")
        order_id = cursor.fetchone()[0]

        cursor.execute(
            """
            INSERT INTO order_items
            (order_id, product_id, quantity, unit_price, subtotal)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                order_id,                                         # FK → orders
                int(row["product_id"]),                            # FK → products
                int(row["quantity"]),                              # Quantity
                float(row["unit_price"]),                          # Unit price
                float(row["quantity"]) * float(row["unit_price"])  # Subtotal
            )
        )
    except Exception as e:
        print("Error inserting order item:", e)
        print(row)
        break

conn.commit()
print("Order items inserted successfully!")

