def generate_sql(query):

    query = query.lower()

    if "all employees" in query:
        return "SELECT * FROM employees;"

    elif "salary greater than" in query:
        number = ''.join(filter(str.isdigit, query))

        if number:
            return f"SELECT * FROM employees WHERE salary > {number};"

        return "SELECT * FROM employees WHERE salary > value;"

    elif "department" in query:
        return "SELECT * FROM employees WHERE department = 'IT';"

    elif "count employees" in query:
        return "SELECT COUNT(*) FROM employees;"

    elif "highest salary" in query:
        return "SELECT * FROM employees ORDER BY salary DESC LIMIT 1;"

    elif "lowest salary" in query:
        return "SELECT * FROM employees ORDER BY salary ASC LIMIT 1;"

    elif "average salary" in query:
        return "SELECT AVG(salary) FROM employees;"

    else:
        return "-- Unable to generate SQL for this request."