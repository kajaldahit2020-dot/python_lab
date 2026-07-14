SELECT * from albums LIMIT  5;
SELECT * from customers;

SELECT firstname , lastname, country
from customers 
LIMIT 5;

SELECT firstname , lastname, country
from customers 
where country = 'Brazil'
and FirstName ='Roberto'
LIMIT 5;

SELECT firstname , lastname, country
from customers 
where country = 'Canada'
LIMIT 5;

--find firstname, lastname and country of 
--brazilian and canadian customers
SELECT  firstname , lastname , country
from customers
where country = 'Brazil' or country='Canada';


SELECT *
from customers
where customers.SupportRepId <= 3 ;  -- <= , = , >=, !=



SELECT FirstName , LastName , Email 
from customers
where email like '%@gmail.com'



SELECT FirstName , LastName , Email 
from customers
where email not like '%@gmail.com'


SELECT FirstName , LastName , Email 
from customers
where email like '%@yahoo.%'

SELECT FirstName , LastName , Email 
from customers
where firstName  like 'A%'


SELECT FirstName , LastName , Email 
from customers
where firstName  like 'A%d'


SELECT FirstName , LastName , Email, country
from customers
where firstName  like 's%' and customers.LastName like '%k' 


SELECT  firstname , lastname , email, country
from customers
where country = 'Brazil' or country='Canada' or country='Poland';


SELECT  firstname , lastname , email, country
from customers
where country in ('Brazil','Canada','Poland');



SELECT *
from invoices
where InvoiceDate between '2009-02-01' and '2009-02-10'
;

--student
--id, name, contact, address, email, class

---chinook.db ma right click garera refresh garne 
CREATE table student (  
id integer, 
name text,
contact integer,
address text
);

SELECT * from student;

insert into student(id, name, contact, address) values
(1, 'ram', 9822512126, 'Nepal'),
(2, 'kajal', 9812548640, 'Kathmandu');


SELECT * from student where address = 'kathmandu';

UPDATE student 
set address = 'KTM'
WHERE  address = 'Kathmandu';


SELECT * from student where name = 'ram';
UPDATE student 
set address = 'KTM'
WHERE  address = 'Kathmandu'

delete from student where name = 'ram';




----homework  question_1
CREATE  table Sales (
id integer,
txn_date string,
customer_name text, 
product_name text,
quantity integer,
price REAL
);
SELECT * from Sales;
insert into Sales(id, txn_date, customer_name, product_name, quantity, price) 
values
(1, '2023-01-01', 'Alice', 'laptop' ,1, 999.99),
(2, '2023-01-02', 'Bob', 'Smartphone', 2, 499.99 ),
(3, '2023-01-03', 'Charlie', 'Headphones', 3, 199.99);



-----homework question_2
create table employee (
id integer,
name text, 
salary REAL,
department text
);


SELECT * from employee;
 
 INSERT INTO employee(id, name, salary, department)
VALUES 
(1, 'john doe', 50000.00, 'sales'),
(2, 'jane smith', 60000.00, 'marketing'),
(3, 'bob johnson', 55000.00, 'IT'); 





--practice queston
--Using DBeaver, create all tables shown in lecture slide using appropriate data types.
--Insert record into respective tables as shown in lecture slide.
--Update stock of Noodles in product table to have value as 300.
--Increase salary of all employee by 10%.
--Delete Record of Shyam from employee table.
--Delete Record from product table with price more than 30.

--1
CREATE table employeess(
id integer,
name Text,
salary real,
department text
);
select * from employeess;
INSERT INTO employee (id, name, salary, department) --insert
VALUES
(1, 'Ram', 50000, 'Sales'),
(2, 'Shyam', 45000, 'Marketing'),
(3, 'Hari', 60000, 'IT');



CREATE table product(
id integer,
name Text,
stock integer,
price real
);
select * from product;
INSERT INTO product (id, name, stock, price) --insert
VALUES
(1, 'Noodles', 100, 25),
(2, 'Biscuits', 200, 20),
(3, 'Chocolate', 150, 50),
(4, 'Juice', 80, 35);


select * from product;
update product
set stock = 300
where name = 'Noodles';

select * from employeess;
UPDATE employeess
set salary = salary * 1.10;

select * from employeess;
DELETE from employeess
where name = 'Shyam';

select * from product;
DELETE from product
where price > 30;


--SELECT queries
--Using DBeaver, load chinook.db and
--List FirstName, LastName and Email from Customers.
--List all fields from Customers table for customer living in Brazil.
--List InvoiceID, CustomerId and Total from Invoices tables with invoice over $10.
--Find record for 10 most expensive invoices from Invoices table.
--List customers from USA whose state is CA.
--Display the first 5 genres whose names start with the letter 'R', ordered alphabetically.
--List records from Invoices tables with invoice is between $10 and $20.

SELECT FirstName , LastName , Email 
from customers;


SELECT FirstName , LastName , Email , country
from customers
where Country = 'Brazil';

SELECT InvoiceID, CustomerID, Total
from Invoices
where total>10;

select *
from invoices 
limit 10;


select *
from customers 
where country = 'USA'
AND  State = 'CA';


SELECT *
from genres 
where name like 'R%'
limit 5;


SELECT *
from invoices 
where Total between 10 and 20;

--2nd day class

SELECT FirstName, LastName, Address --2nd position
from customers
where FirstName like '_a%'



SELECT FirstName, LastName, Address --3nd position
from customers
where FirstName like '__a%'

SELECT InvoiceDate, BillingCountry, Total
FROM invoices 
ORDER by total DESC
limit 5;



SELECT InvoiceDate, BillingCountry, Total
FROM invoices 
ORDER by total ASC
limit 5;







