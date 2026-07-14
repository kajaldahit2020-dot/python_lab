create table from sales(
    id integer,
    txn_date string,
    customer_name text,
    product_name text,
    quantity integer,
    price real
);
select from sales;
insert into sales(id, txn_date, customer_name, product_name, quanlity, price)
values
(1, '2023-01-01', 'Alice', 'Laptop', 1, 999.99),
(2, '2023-01-02', 'BOb', 'Smartphone', 2, 499.99),
(3, '2023-01-03', 'Charlie', 'Headphones', 3, 199.99);




create table employee(
    id integer,
    name text,
    salary real,
    department text
)
select from employee(id, name, salary, department)
values
(1, 'John Doe', '50000.00', 'sales'),
(2, 'Jane Smith', 60,000, 'marketing'),
(3, 'Bob Johnson', 55000.00, 'IT');