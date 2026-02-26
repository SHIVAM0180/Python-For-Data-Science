create database student;

use student;

drop table students;

CREATE TABLE students (
  id INT PRIMARY KEY,
  name VARCHAR(50),
  age INT,
  gender VARCHAR(10),
  city VARCHAR(50),
  course VARCHAR(50),
  marks INT,
  admission_date DATE
);

INSERT INTO students VALUES
(1, 'Rahul', 20, 'Male', 'Delhi', 'BCA', 85, '2023-07-01'),
(2, 'Priya', 21, 'Female', 'Mumbai', 'BBA', 90, '2023-07-03'),
(3, 'Aman', 19, 'Male', 'Delhi', 'BCA', 75, '2023-07-05'),
(4, 'Sneha', 22, 'Female', 'Pune', 'MBA', 88, '2023-07-07'),
(5, 'Rohit', 23, 'Male', 'Mumbai', 'BCA', 60, '2023-07-09'),
(6, 'Neha', 20, 'Female', 'Delhi', 'MBA', 95, '2023-07-11'),
(7, 'Karan', 21, 'Male', 'Pune', 'BBA', 70, '2023-07-13'),
(8, 'Anjali', 19, 'Female', 'Delhi', 'BCA', 82, '2023-07-15'),
(9, 'Vikas', NULL, 'Male', 'Jaipur', 'BCA', 55, '2023-07-17'),
(10, 'Meena', 22, 'Female', NULL, 'MBA', 91, '2023-07-19'),
(11, 'Arjun', 24, 'Male', 'Delhi', NULL, 65, '2023-07-21'),
(12, 'Pooja', 20, 'Female', 'Mumbai', 'BBA', NULL, '2023-07-23'),
(13, 'Ramesh', NULL, 'Male', 'Pune', 'BCA', 72, '2023-07-25'),
(14, 'Kavita', 23, 'Female', 'Delhi', 'MBA', 89, NULL),
(15, 'Suresh', 21, 'Male', 'Jaipur', 'BBA', 77, '2023-07-29'),
(16, 'Nikita', 19, 'Female', 'Mumbai', 'BCA', 84, '2023-07-30'),
(17, 'Deepak', 22, 'Male', NULL, 'MBA', 68, '2023-08-01'),
(18, 'Simran', NULL, 'Female', 'Delhi', 'BBA', 92, '2023-08-03'),
(19, 'Manish', 23, 'Male', 'Pune', 'BCA', NULL, '2023-08-05'),
(20, 'Aarti', 20, 'Female', 'Jaipur', 'MBA', 87, NULL);

select * from students;

select count(*) age from students;

select count(*) marks from students where marks is null;

select count(*), max(marks) from students;

select * from students order by city;

select * from students where marks > 80;

select * from students where gender = "male" and course = "bca" and marks > 80;

select * from students where gender = "female" or marks < 50 ;

select * from students where not course = "bca";

update students set city = "Surat" where id = 17;
select * from students;

delete from students where id = 20;
select * from students;

select min(marks) from students;

select max(age) from students;

select count(age) as coun from students;

select * from students where name like "a%"; -- whose name start with 'a' character...

select * from students where name like "%a"; -- whose name end with 'a' character...

SELECT * FROM students
WHERE city LIKE '%m%'; -- center character like 'm'

SELECT * FROM students
WHERE name LIKE 'm%a'; -- start with 'm' character and end with 'a' character

SELECT * FROM students
WHERE city LIKE '%r__'; 

select * from students where city in("surat","mumbai","delhi");

select * from students where city not in("surat","mumbai","delhi");

select * from students where city in(select city from students where city like "m%");

select * from students where marks between 90 and 100 and name like "s%";

select * from students where marks not between 90 and 100;

-- Foreign Key Concept --

CREATE TABLE student(
  student_id INT PRIMARY KEY,
  name VARCHAR(50)
);

INSERT INTO student VALUES
(1,'Rahul'),
(2,'Priya'),
(3,'Aman'),
(4,'Neha'),
(5,'Karan');

CREATE TABLE orders (
  order_id INT PRIMARY KEY,
  student_id INT,
  course VARCHAR(50),
  fees INT,
  FOREIGN KEY (student_id) 
  REFERENCES student(student_id)
);

INSERT INTO orders VALUES
(101,1,'BCA',30000),
(102,2,'MBA',50000),
(103,1,'Data Science',70000),
(104,3,'BBA',25000),
(105,4,'MCA',40000),
(106,2,'Analytics',45000);

select * from student;

select * from student
inner join
orders on student.student_id = orders.student_id;

-- Access The Properties --

select student.name,orders.course from student
inner join orders
on student.student_id = orders.student_id;

-- Left Join --

select * from student
left join orders
on student.student_id = orders.student_id;

-- Right Join --

select * from orders
left join student
on student.student_id = orders.student_id;

-- Full Join --

SELECT * FROM student
FULL JOIN orders
ON student.student_id = orders.student_id;

-- Union --

SELECT student_id, name FROM student
UNION
SELECT student_id, course FROM orders;

-- Union All --

SELECT student_id, name FROM student
UNION All
SELECT student_id, course FROM orders;

-- SQL Operators --

select 10 + 20;

select 70 - 30;

select 20 * 5;

select 10 / 5;

select 10 % 3;