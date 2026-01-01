USE fleximart_dw;

INSERT INTO dim_date VALUES
(20240101,'2024-01-01','Monday',1,1,'January','Q1',2024,0),
(20240102,'2024-01-02','Tuesday',2,1,'January','Q1',2024,0),
(20240103,'2024-01-03','Wednesday',3,1,'January','Q1',2024,0),
(20240104,'2024-01-04','Thursday',4,1,'January','Q1',2024,0),
(20240105,'2024-01-05','Friday',5,1,'January','Q1',2024,0),
(20240106,'2024-01-06','Saturday',6,1,'January','Q1',2024,1),
(20240107,'2024-01-07','Sunday',7,1,'January','Q1',2024,1),
(20240108,'2024-01-08','Monday',8,1,'January','Q1',2024,0),
(20240109,'2024-01-09','Tuesday',9,1,'January','Q1',2024,0),
(20240110,'2024-01-10','Wednesday',10,1,'January','Q1',2024,0),

(20240201,'2024-02-01','Thursday',1,2,'February','Q1',2024,0),
(20240202,'2024-02-02','Friday',2,2,'February','Q1',2024,0),
(20240203,'2024-02-03','Saturday',3,2,'February','Q1',2024,1),
(20240204,'2024-02-04','Sunday',4,2,'February','Q1',2024,1),
(20240205,'2024-02-05','Monday',5,2,'February','Q1',2024,0),
(20240206,'2024-02-06','Tuesday',6,2,'February','Q1',2024,0),
(20240207,'2024-02-07','Wednesday',7,2,'February','Q1',2024,0),
(20240208,'2024-02-08','Thursday',8,2,'February','Q1',2024,0),
(20240209,'2024-02-09','Friday',9,2,'February','Q1',2024,0),
(20240210,'2024-02-10','Saturday',10,2,'February','Q1',2024,1);


INSERT INTO dim_product (product_id, product_name, category, subcategory, unit_price) VALUES
('P001','iPhone 14','Electronics','Mobile',70000),
('P002','Samsung TV','Electronics','TV',55000),
('P003','HP Laptop','Electronics','Laptop',65000),
('P004','Nike Shoes','Fashion','Footwear',4500),
('P005','Adidas T-Shirt','Fashion','Clothing',2500),
('P006','Levis Jeans','Fashion','Clothing',4000),
('P007','Sofa Set','Home','Furniture',35000),
('P008','Dining Table','Home','Furniture',42000),
('P009','Mixer Grinder','Home','Appliance',6000),
('P010','Headphones','Electronics','Accessory',3000),
('P011','Smart Watch','Electronics','Wearable',12000),
('P012','Jacket','Fashion','Clothing',5000),
('P013','Bed','Home','Furniture',48000),
('P014','Air Fryer','Home','Appliance',9000),
('P015','Bluetooth Speaker','Electronics','Accessory',8000);


INSERT INTO dim_customer (customer_id, customer_name, city, state, customer_segment) VALUES
('C001','Rahul Sharma','Delhi','Delhi','Retail'),
('C002','Amit Verma','Mumbai','Maharashtra','Retail'),
('C003','Priya Singh','Bangalore','Karnataka','Retail'),
('C004','Neha Gupta','Delhi','Delhi','Corporate'),
('C005','Rohit Mehta','Mumbai','Maharashtra','Corporate'),
('C006','Anjali Jain','Pune','Maharashtra','Retail'),
('C007','Suresh Rao','Bangalore','Karnataka','Retail'),
('C008','Kiran Patel','Ahmedabad','Gujarat','Corporate'),
('C009','Manish Yadav','Delhi','Delhi','Retail'),
('C010','Pooja Nair','Kochi','Kerala','Retail'),
('C011','Arjun Malhotra','Chandigarh','Punjab','Corporate'),
('C012','Sneha Kulkarni','Pune','Maharashtra','Retail');

INSERT INTO fact_sales
(date_key, product_key, customer_key, quantity_sold, unit_price, discount_amount, total_amount)
VALUES
(20240101,1,1,1,70000,2000,68000),
(20240102,2,2,1,55000,3000,52000),
(20240103,3,3,2,65000,5000,125000),
(20240104,4,4,2,4500,500,8500),
(20240105,5,5,3,2500,0,7500),
(20240106,6,6,1,4000,200,3800),
(20240107,7,7,1,35000,3000,32000),
(20240108,8,8,1,42000,2000,40000),
(20240109,9,9,2,6000,500,11500),
(20240110,10,10,1,3000,0,3000),

(20240201,11,11,1,12000,1000,11000),
(20240202,12,12,2,5000,500,9500),
(20240203,13,1,1,48000,4000,44000),
(20240204,14,2,1,9000,500,8500),
(20240205,15,3,2,8000,1000,15000),

(20240206,1,4,1,70000,3000,67000),
(20240207,2,5,1,55000,2000,53000),
(20240208,3,6,1,65000,5000,60000),
(20240209,4,7,2,4500,0,9000),
(20240210,5,8,4,2500,0,10000);
