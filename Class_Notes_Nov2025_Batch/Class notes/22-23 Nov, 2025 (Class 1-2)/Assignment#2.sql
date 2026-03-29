--- 
CREATE TABLE Student (
StudentID INT Primary Key,
FirstName VARCHAR(20),
LastName VARCHAR(20),
DOB Date

);

DESC Student;

CREATE TABLE Courses (
CourseID INT Primary Key,
CourseName Varchar(10),
CreditHours INT

);

DESC Courses;


CREATE TABLE Enrollment (
EnrollmentID INT Primary Key,
StudentID INT,
CourseID INT,
EnrollmentDate DATE,
Foreign Key(StudentID) references Student(StudentID) ON DELETE CASCADE,
Foreign Key(CourseID) references Courses(CourseID) ON DELETE CASCADE

);

CREATE TABLE Enrollment2 (
EnrollmentID INT Primary Key,
StudentID INT,
CourseID INT,
EnrollmentDate DATE,
Foreign Key(StudentID) references Student(StudentID) ON UPDATE SET NULL,
Foreign Key(CourseID) references Courses(CourseID) ON DELETE SET NULL

);

DESC Enrollment2;

INSERT INTO Student Values (101, 'Avyan', 'Tripathi', '2021-06-11'),
(102, 'Priyansh', 'Kulkarni', '2020-12-28'),
(103, 'Reyansh', 'Naik', '2020-09-15'),
(104, 'Shivansh', 'Patil', '2019-12-08'),
(105, 'Varad', 'Gangne', '2019-08-11');

SELECT * FROM Student;

INSERT INTO Courses VALUES (201,'Maths',45),
(202,'English',40),
(203,'Craft',25),
(204,'Sports',15),
(205,'GK',35);

SELECT * FROM Courses;

DESC Enrollment;
INSERT INTO Enrollment2 VALUES (306,102,203,'2025-11-20'),
(302,105,201,'2025-11-01'),
(303,102,202,'2025-01-21'),
(304,102,204,'2025-03-22'),
(305,103,201,'2025-04-23');

SELECT * FROM Enrollment1;


INSERT INTO Enrollment VALUES (303,107,203,'2025-11-30'),
(304,108,201,'2025-11-11');

DELETE FROM Enrollment WHERE EnrollmentID=302;


---- 6) 

---- 6a) 
SELECT * FROM Student;
DELETE FROM Student WHERE StudentID = 101;
SELECT * FROM Enrollment;


--- 6c) 
SELECT * FROM Student;
DELETE FROM Student WHERE StudentID = 104;
SELECT * FROM Enrollment;

--- 6d) 
SELECT * FROM Student;
UPDATE Student SET StudentID = '111' WHERE StudentID =105;
SELECT * FROM Enrollment2;

SELECT VERSION();
