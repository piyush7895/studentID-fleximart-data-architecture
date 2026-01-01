# NoSQL Database Analysis – FlexiMart


## Section A: Limitations of Relational Database (RDBMS)

MySQL, which is a relational database, is suited for situations that involve a static structure. However, it has many challenges when it's considered for modern online business.

Each product will have various features.
“For example, when we're talking about laptops, we need RAM and processor, and when we're discussing shoes,

These would require many additional columns or additional tables in the case of MySQL.

Changes in schema occur often.     
     Frequent

Each new type of product can mean a change in table structure, a very time-consuming activity. Reviews written by customers are a case of nested data In storing the reviews in relational tables, the process involves several joins, thus making the queries slow and complicated. Owing to these drawbacks, the management of highly diverse product data turns out to be inefficient in an RDBMS.


## Section B: Benefits of Using MongoDB (NoSQL)

MongoDB works with flexible and varied product data.

MongoDB has a flexible schema.

Each product may have different fields without changing the database structure.

It supports the embedding of documents.

Customer reviews can be stored directly inside the product document. MongoDB enables horizontal scaling. Because it distributes data across multiple servers, it will be able to handle large product catalogs. Due to these features, MongoDB is more suitable for dynamic product catalogs.


## Section C: Trade-offs of Using MongoDB

While MongoDB

Though MongoDB has many advantages, it also has some disadvantages.

MongoDB lacks strict linking rules like foreign keys.

Handling complex transactions and joins is more difficult compared to relational databases.

Hence, MongoDB is preferred in terms of flexibility, and MySQL in terms of data integrity.