--- Assignment#1 

--- 1) Create a database
CREATE DATABASE employee_attendance;

--- 2) Create the following tables
USE employee_attendance;

CREATE TABLE Employees (
employee_id INT,
employee_name VARCHAR(100),
data_of_joining DATE,
position VARCHAR(50),
salary DECIMAL(12,2)

);

DESC Employees;

CREATE TABLE Attendance (
attendance_id INT,
employee_id INT,
attendance_date DATE,
status VARCHAR(10)

);

DESC Attendance;

--- 3) Insert sample data

INSERT INTO Employees 
VALUES (101,'Tushar','2012-08-25','Team Lead',20500.25),
(102,'Vishal','2013-04-15','Sofware Tester',34700.25),
(103,'Pankaj','2013-04-15','Sofware Tester',34700.85),
(104,'Mohan','2012-08-20','Associate Manager',55500.25),
(105,'Bhabani','2008-01-11','Associate',45800.65);

SELECT * FROM Employees;

INSERT INTO Attendance VALUES
(1,101,'2025-07-13','Preset'),
(2,101,'2025-11-03','Absent'),
(3,101,'2025-10-11','Preset'),
(4,101,'2025-09-19','Preset'),
(5,101,'2025-08-15','Absent'),
(6,102,'2025-07-13','Preset'),
(7,103,'2025-11-03','Absent'),
(8,104,'2025-10-11','Absent'),
(9,105,'2025-09-19','Preset'),
(10,105,'2025-08-15','Absent'),
(11,101,'2025-07-13','Preset'),
(12,102,'2025-11-03','Absent'),
(13,103,'2025-10-11','Absent'),
(14,104,'2025-09-19','Preset'),
(15,105,'2025-08-15','Absent');

SELECT * FROM Attendance;

--- 4) Alter table
--- Add a new column email (VARCHAR(100)) to the Employees table.
ALTER TABLE Employees ADD COLUMN email VARCHAR(100);
DESC Employees;

--- Modify the salary column to DECIMAL(15, 2) for better precision.
ALTER TABLE Employees MODIFY salary decimal(15,2);

--- 5) Use Date Functions
SELECT employee_id, count(*) AS No_of_presnt_days FROM Attendance
WHERE attendance_date >= current_date() - 30 AND attendance_date <= current_date()
GROUP BY employee_id
ORDER BY employee_id;


---- 6) Truncate Employees
TRUNCATE TABLE Employees;

SELECT * FROM Employees;


--- 7) Drop Employees
DROP TABLE Employees;
