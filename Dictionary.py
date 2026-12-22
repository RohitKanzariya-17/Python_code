# 1. Create Dictionary
student = {
    "name": "Rohit",
    "age": 20,
    "course": "B.Sc IT",
    "city": "Rajkot"
}

# 2. Access Values
print("Student Name:", student["name"])
print("Student Age:", student.get("age"))

# 3. Add New Item
student["college"] = "Atmiya University"

# 4. Update Existing Value
student["age"] = 21

# 5. Update Multiple Values
student.update({
    "city": "Ahmedabad",
    "grade": "A"
})

# 6. Get All Keys
print("Keys:", student.keys())

# 7. Get All Values
print("Values:", student.values())

# 8. Get All Key-Value Pairs
print("Items:", student.items())

# 9. Check Key Exists
if "name" in student:
    print("Name is available")

# 10. Dictionary Length
print("Total Items:", len(student))

# 11. Loop Through Dictionary
print("\nStudent Details:")

for key, value in student.items():
    print(key, ":", value)

# 12. Copy Dictionary
new_student = student.copy()
print("\nCopied Dictionary:", new_student)

# 13. Set Default Value
student.setdefault("country", "India")

# 14. Remove Item Using pop()
student.pop("grade")

# 15. Remove Last Inserted Item Using popitem()
student.popitem()

# 16. Delete Specific Key Using del
del student["course"]

# 17. Clear Dictionary
student.clear()

print("\nFinal Dictionary:", student)