CREATE DATABASE sqlquery;
USE sqlquery; 

CREATE TABLE DOCTOR(
Doctor_id int primary KEY,
first_name  VARCHAR(50),
last_name  VARCHAR(50),
Email  VARCHAR(50) UNIQUE not null,
salary int ,
mobile VARCHAR(11) not null,
sex char(1),
age int,
Experience VARCHAR(500),
specialization VARCHAR(100)
);
CREATE TABLE staff(
staff_id int primary KEY,
first_name  VARCHAR(50),
last_name  VARCHAR(50),
Email  VARCHAR(50) UNIQUE not null,
salary int ,
mobile VARCHAR(11) not null,
sex char(1),
age int,
Experience VARCHAR(500)
);
CREATE TABLE patient(
patient_id int primary KEY,
first_name  VARCHAR(50),
last_name  VARCHAR(50),
Email  VARCHAR(50) UNIQUE not null,
mobile VARCHAR(11) not null,
sex char(1),
age int,
medical_history VARCHAR(500)
);
CREATE TABLE Children_of_DOCTOR(
Children_of_Doctor_id int,
Doctor_id int  REFERENCES Doctor(Doctor_id),
first_name  VARCHAR(50),
last_name  VARCHAR(50),
sex char(1),
age int
);
CREATE TABLE Children_of_staff(
Children_of_staff_id int,
staff_id int  REFERENCES staff(staff_id),
first_name  VARCHAR(50),
last_name  VARCHAR(50),
sex char(1),
age int
);
   SELECT*from Children_of_DOCTOR;
   SELECT*from DOCTOR;
   SELECT*from Children_of_staff;
   SELECT*from staff;
   SELECT*from patient;



