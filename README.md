Staff Service Management System

Hebzibar Virtual Academy – Practical Assessment

👤 Student Information

Name: Ojo Olamilekan

Student ID: gr11001111

Program: Server, Database & Cloud Fundamentals

Courses Covered: Course 1 – Course 3

📌 Project Overview

This project demonstrates a basic staff service management system built using Python and SQL (SQLite/MariaDB concepts).

The purpose of this project is to show:

Understanding of server-side logic

Ability to store and retrieve data from a database

Use of Python as backend logic

Practical application of SQL commands

Clear documentation and feedback handling

🧠 Learning Objectives Demonstrated

How a server interprets Python scripts

How databases store structured data

How SQL commands interact with tables

How feedback flows between user and system (two-way interaction)

Practical problem-solving when tools differ (MySQL → MariaDB)

🗂️ Project Structure
staff-service/
│
├── app.py           # Main Python application
├── staff.db         # SQLite database file
└── README.md        # Project documentation

🛠️ Technologies Used

Python 3

SQLite (via sqlite3 module)

SQL (CREATE, INSERT, SELECT)

Command Line / PowerShell

Git & GitHub

Note: SQLite was used for simplicity and portability.
On Linux systems, MariaDB was used instead of MySQL due to compatibility.

▶️ How to Run the Project

Ensure Python is installed:

python --version


Run the application:

python app.py


The script:

Creates a database (if not existing)

Creates a staff table

Inserts sample staff data

Retrieves and displays stored records

🧪 Sample SQL Operations Used
CREATE TABLE staff (
  id INTEGER PRIMARY KEY,
  name TEXT,
  department TEXT
);

INSERT INTO staff (name, department)
VALUES ('Ojo Olamilekan', 'IBEDC Staff Service');

SELECT * FROM staff;

🔁 Two-Way Feedback Mechanism (Concept)

This project also demonstrates a feedback loop:

User → System: Input data and service requests

System → User: Output, confirmation, or stored records

This reflects real-world communication between:
Student → Mentor → Student

⚠️ Challenges & Solutions
Challenge	Solution
Azure account creation failed	Switched to AWS EC2
MySQL issues on Linux	Used MariaDB
Command errors	Verified OS and corrected paths

These adjustments show adaptability and understanding, not failure.

✅ Outcome

Successfully built and ran a Python + SQL project

Stored and retrieved data correctly

Demonstrated server and database fundamentals

Published work to a public GitHub repository

📎 Submission Notes

This repository is submitted as part of the Hebzibar Virtual Academy progression assessment and reflects hands-on practical learning across Courses 1–3.

🙏 Acknowledgement

Special thanks to Hebzibar Virtual Academy mentors for guidance and review.
