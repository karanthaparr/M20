# Student Subject Record Cleaner

# 1. Create a dictionary of student records (ID -> record)
students = {
    101: {"name": "Asha", "subject": "Maths"},
    102: {"name": "Ravi", "subject": "Physics"},
    103: {"name": "Meena", "subject": "Chemistry"},
    104: {"name": "Ravi", "subject": "Physics"},   # duplicate of 102
    105: {"name": "Test User", "subject": "N/A"},  # unwanted entry
}
print("Initial records:", len(students))

# 2. Access values safely with .get()
print(students.get(101, "Record not found"))
print(students.get(999, "Record not found"))   # missing key, no KeyError

# 3. Add and update records
students[106] = {"name": "Karan", "subject": "International Trade"}   # add
students[103]["subject"] = "Biology"                                  # update a value
students.update({107: {"name": "Divya", "subject": "English"}})       # add via update()

# 4. Remove unwanted entries
students.pop(105, None)   # safe removal, no error if the key is missing

# 5. Remove duplicate entries (same name + subject)
seen = set()
duplicate_ids = []
for sid, record in students.items():
    key = (record["name"], record["subject"])
    if key in seen:
        duplicate_ids.append(sid)
    else:
        seen.add(key)

for sid in duplicate_ids:      # delete after the loop, not during it
    del students[sid]

# 6. Check the dictionary length
print("Records after cleaning:", len(students))

# 7. Iterate through the final records
print("\nFinal Student Records")
for sid, record in students.items():
    print(f"ID: {sid} | Name: {record['name']} | Subject: {record['subject']}")