from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["company_db"]
employees = db["employees"]
departments = db["departments"]

employees.delete_many({})
departments.delete_many({})

# 1. insert_one / insert_many - 5 employees
employees.insert_one({"name": "Arun", "dept": "IT", "salary": 50000})
employees.insert_many([
    {"name": "Priya", "dept": "IT", "salary": 60000},
    {"name": "Rahul", "dept": "HR", "salary": 40000},
    {"name": "Divya", "dept": "HR", "salary": 45000},
    {"name": "Kiran", "dept": "Sales", "salary": 55000},
])

departments.insert_many([
    {"dept": "IT", "location": "Chennai"},
    {"dept": "HR", "location": "Coimbatore"},
    {"dept": "Sales", "location": "Madurai"},
])

# 2. find() - IT dept employees
print("IT Employees:")
for emp in employees.find({"dept": "IT"}):
    print(emp)

# 3. update_one - salary change
employees.update_one({"name": "Arun"}, {"$set": {"salary": 58000}})
print("Updated Arun:", employees.find_one({"name": "Arun"}))

# 4. Aggregation - $match + $group - avg salary per dept
pipeline = [
    {"$match": {"salary": {"$gte": 40000}}},
    {"$group": {"_id": "$dept", "avg_salary": {"$avg": "$salary"}}}
]
print("Avg Salary:")
for row in employees.aggregate(pipeline):
    print(row)

# 5. $lookup - join employees + departments
lookup_pipeline = [
    {"$lookup": {
        "from": "departments",
        "localField": "dept",
        "foreignField": "dept",
        "as": "dept_info"
    }}
]
print("Lookup:")
for row in employees.aggregate(lookup_pipeline):
    print(row)
