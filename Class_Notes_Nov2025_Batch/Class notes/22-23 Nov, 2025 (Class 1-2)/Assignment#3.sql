SELECT CURDATE();

SELECT DAY(CURDATE());
SELECT MONTH(CURDATE());
SELECT YEAR(CURDATE());


CREATE TABLE ORDERS (
Order_id INT,
customer_id INT,
order_date DATE,
order_amount INT

);

DESC ORDERS;

INSERT INTO Orders VALUES (101,202,'2025-01-01',10000.35),
(102,205,'2025-05-21',12000.35),
(103,201,'2025-09-11',15000.85),
(104,201,'2025-09-15',16500.75),
(105,205,'2025-09-20',19800.65);

SELECT * FROM Orders;

CREATE TABLE PRODUCTS (
category VARCHAR(10),
subcategory VARCHAR(20),
revenue DECIMAL(10,2)

);

DESC PRODUCTS;

INSERT INTO Products VALUES ('Stationery','Writing',1532.55),
('Stationery','Writing',1002.55),
('Gifts','Kids-Gifts',1982.55),
('Gifts','Toddler-Gifts',3432.55),
('Clothing','Woolen',6732.55);

SELECT * FROM Products;

CREATE TABLE EMPLOYEES (
emp_id INT,
job_title VARCHAR(10),
Salary DECIMAL(10,2),
hire_date DATE,
department VARCHAR(5)

);

DESC Employees;

INSERT INTO Employees VALUES (201,'Sw Eng',12000.45,'2013-04-15','IT'),
(202,'Sr Sw Eng',23000.45,'2013-04-15','HR'),
(203,'Ld Sw Eng',45000.45,'2013-04-15','IT'),
(204,'Team Lead',56000.45,'2013-04-15','Sales'),
(205,'Sw Eng',102000.45,'2013-04-15','IT');

SELECT * FROM Employees;

---- 1) 
SELECT * FROM Orders;
SELECT Customer_id,Count(Order_id) as Total_order_placed FROM Orders
GROUP BY Customer_id
ORDER BY Customer_id;


--- 2) 
SELECT * FROM Products;
SELECT Category,SUM(Revenue) as Total_revenue FROM Products
GROUP BY Category
ORDER BY Category;

---3) 

---- 4) 
SELECT YEAR(Hire_date),COUNT(Emp_id) as No_of_employees FROM Employees
GROUP BY 1
ORDER BY 1 DESC; 

