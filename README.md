# AI SQL Generator

A simple AI-inspired SQL Generator built using Python and Streamlit.

This project converts plain English requests into SQL queries. It is designed as a beginner-friendly project for learning natural language processing concepts and SQL query generation.

---

# Features

* Convert English to SQL
* Beginner-friendly interface
* Instant SQL generation
* Supports common employee database queries
* Lightweight and easy to customize

---

# Project Structure

```text
ai-sql-generator/
│
├── app.py
├── requirements.txt
├── README.md
│
├── src/
│   └── sql_generator.py
│
└── screenshots/
    └── demo.png
```

---

# Technologies Used

* Python
* Streamlit

---

# Installation

## Clone Repository

```bash
git clone https://github.com/summykumari567/ai-sql-generator.git
```

```bash
cd ai-sql-generator
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Application

```bash
streamlit run app.py
```

---

# Example Inputs

### Example 1

Input

```text
Show all employees
```

Output

```sql
SELECT * FROM employees;
```

---

### Example 2

Input

```text
Show all employees with salary greater than 50000
```

Output

```sql
SELECT * FROM employees WHERE salary > 50000;
```

---

### Example 3

Input

```text
Show highest salary
```

Output

```sql
SELECT * FROM employees ORDER BY salary DESC LIMIT 1;
```

---

### Example 4

Input

```text
Count employees
```

Output

```sql
SELECT COUNT(*) FROM employees;
```

---

# How It Works

1. Enter an English query.
2. Click **Generate SQL**.
3. The application identifies keywords.
4. A SQL query is generated and displayed.

---

# Use Cases

* SQL Learning
* Database Practice
* Students
* Developers
* Interview Preparation
* Beginner AI Projects

---

# Future Improvements

* OpenAI API integration
* Support for multiple tables
* JOIN query generation
* INSERT, UPDATE, DELETE query generation
* Query explanation
* SQL syntax validation
* Export SQL to file

---

# Screenshots

Store screenshots in:

```text
screenshots/demo.png
```

---

# Learning Outcomes

This project demonstrates:

* Python Programming
* Streamlit Development
* String Processing
* SQL Basics
* Rule-Based NLP
* Git and GitHub Workflow

---

# Author

**Summy Kumari**

GitHub:
https://github.com/summykumari567

---

# License

MIT License

This project is open source and intended for learning, portfolio, and educational purposes.
