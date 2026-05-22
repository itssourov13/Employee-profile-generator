print("💼 EMPLOYEE PROFILE GENERATOR 💼")
print("=" * 40)

# Input data
first_name = "John"
last_name = "Doe"
age = 28
position = "Data Analyst"
salary = 75000
experience = 5
employee_code = "DEV-2026-JD-001"

# Full name
full_name = first_name + " " + last_name

# Address
address = "123 Main Street"
address += ", Apartment 4B"

# Info building
employee_info = f"{full_name} is {age} years old and works as a {position}"
experience_info = f"Experience: {experience} years"

# Code breakdown
department = employee_code[0:3]
year_code = employee_code[4:8]
initials = employee_code[9:11]

# Bonus analysis
is_senior = experience >= 5
salary_level = "High 💰" if salary >= 70000 else "Normal 💵"

# Output
print("👤 NAME       :", full_name)
print("🎂 AGE        :", age)
print("🏢 POSITION   :", position)
print("🏠 ADDRESS    :", address)
print("💼 INFO       :", employee_info)
print("📊 EXPERIENCE :", experience_info)
print("💰 SALARY     :", salary)
print("⭐ LEVEL      :", salary_level)

print("\n🧾 CODE BREAKDOWN")
print("Department :", department)
print("Year Code  :", year_code)
print("Initials   :", initials)

print("\n📌 STATUS REPORT")
print("Senior Employee:", is_senior)

print("=" * 40)
print("🚀 PROFILE GENERATED SUCCESSFULLY")

