## Problem statement
- Using MySQL database (or other relational database, for example, PostgreSQL) to create a data schema corresponding to the files in the attachment (many-to-one relationship)
- Write a script to load these two files and write data to the database.

## Necessary queries to the database
- List of rooms and the number of students in each of them
- 5 rooms with the smallest average age of students
- 5 rooms with the largest difference in the age of students
- List of rooms where different-sex students live

## Requirements and comments
- Propose options for optimizing queries using indexes
- As a result we need to generate a SQL query that adds the required indexes.
- Unload the result in JSON or XML format
- All the “math” should be done at the database level
- The command interface should support the following input parameters
- students (path to students file)
- rooms (path to the rooms file)
- format (output format: xml or json)
- use OOP and SOLID
- no ORM (use SQL)

## Before you begin the task 
- Make sure you have understood the condition correctly 
- Created and configured the virtual environment 
- Designed the architecture 