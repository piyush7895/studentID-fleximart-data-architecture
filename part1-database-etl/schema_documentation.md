# FlexiMart Database Schema Documentation

# Overview
In this document, the database schema for the FlexiMart e-commerce platform will be described.
The data base maintains customer, product, and order data in a structured

and normalized relational form capable of supporting analytics and business reporting.

## Entity Relationship Description
#### Property: identity

_Purpose
Holds all the necessary information about clients who make orders using FlexiMart.
**Attributes
– customer_id : Unique identifier of all customers (Primary key)
- first_name: First name of the customer
- last_name: Last name of customer
- email: The customer's email (Unique, required)

- phone: Customer phone number
- city: City where the customer lives
- registration_date: The date at which the customer has registered **Relationship - One customer may record MANY orders (One-to-many relationship between the `orders`)

### ENTITY: products
Purpose:
It contains information about the available products for sale on FlexiMart.

**Properties
- product_id: Identification number for each product (Primary Key)
- product_name: Name of the product
• Category: Product category (for example, Electronics or Clothing).
- price 
  |  Price of the product

- stock_quantity: Available stock quantity
**Relationship

One product being able to have MANY order items

(One-to-many relationship between the `orders`)
---

### ENTITY: orders
**Purpose
It stores information regarding each order made by the customers.
**Traits
- order_id: Unique id assigned to orders (Primary Key)

- customer_id: This is a foreign key referencing the customer who made the order.
- order_date: Date when the order was placed
- total_amount: The total value of the order - status: The status of the order (for example: Pending, **Relationship - One customer can have MANY orders - One order can have MANY order items)

## ENTITY: order_items
**Purpose:** The
Maintains detailed product-level information for each order.

**Characteristics:**
- order_item_id: Unique identifier for every order item (Primary Key)
- order_id: References the related order (Foreign Key)
- product_id: References to the concerned product (Foreign Key)
- quantity: Number of units purchased
- unit_price: Unit price at the time of purchase

- subtotal: Total cost for the item quantity × unit_price
**Relationships:**

- Many order items belong to ONE order

- Many order items reference ONE product

---

## Explanation of Normalization (3NF)
The database scheme for FlexiMart is based on the Third Normal Form, which ensures consistency in data.
and avoid redundancy.
Each table stores data about one entity, and all non-key attributes depend only on the primary key. For example, customer details like name and e-mail are stored. only in the customers table and not duplicated in the orders table, so too product This is because the information is stored separately in the `products` table.

Functional Dependencies:
- customer_id → first_name, last_name, email, phone, city, registration_date
- product_id → product_name, category, price, stock_quantity
- order_id → customer_id, order_date, total_amount, status
- order_item_id → order_id, product_id, quantity, unit_price, subtotal

There are no partial dependencies since all tables utilize single-column primary keys.
There are no transitive dependencies since non-key attributes depend on no other

Non-key attributes
This design avoids:
- **Update Anomalies:** One and only one place is changed when any change is made to the data of customers or products.

- **Insert anomalies:** It is possible to insert a new customer or product independently. 

- **Delete anomalies**: Customer and product information will not be deleted when deleting an order. Thus, the schema is well-normalized and ready for both analytical and transactional purposes.

## Sample Data Representation

### customers

 customer_id   first_name   last_name   email               city   
  1            Rahul        Sharma      rahul@gmail.com      Delhi  
  2            Neha         Verma       neha@gmail.com       Mumbai 

### products

 product_id    product_name    category       price     stock_quantity 
 1             Mobile Phone    Electronics    15000      20             
 2             Headphones      Electronics    2000       50    

 ### orders

  order_id     customer_id     order_date     total_amount    status 
  1              1             2024-01-10     17000           Completed 
  2              2             2024-01-12     2000            Pending    


### order_items

  order_item_id    order_id    product_id    quantity    unit_price    subtotal   
   1                 1           1             1           15000         15000      
   2                 1           2             1           2000          2000       


