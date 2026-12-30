import pymongo
myclient = pymongo.MongoClient("mongodb://localhost:27017/")
mydb = myclient["studentdb"]
mycol = mydb["students"]
mylist = [
 {
 "studentID": 1020,
 "student_name": "sahana",
 "age": 16,
 "course": "BCA"
 },
 {
 "studentID": 1030,
 "student_name": "sakshika",
 "age": 17,
 "course": "BCOM"
 },
 {
 "studentID": 1040,
 "student_name": "yuga", "age": 18,
 "course": "BBA"
 }
]
mycol.insert_many(mylist)
print("All student records:")
for x in mycol.find({}, {"_id": 0}):
 print(x)
print("\nSearch based on student name:")
for x in mycol.find({"student_name": "yuga"}, {"_id": 0}):
 print(x)
print("\nAge greater than 17:")
for x in mycol.find({"age": {"$gt": 17}}, {"_id": 0}):
 print(x)
print("\nAge greater than or equal to 17:")
for x in mycol.find({"age": {"$gte": 17}}, {"_id": 0}):
 print(x) print("\nSearch using student ID:")
for x in mycol.find(
 {"studentID": {"$in": [1020, 1040]}},
 {"_id": 0}
):
 print(x)
Output
All student records:
{'studentID': 1020, 'student_name': 'sahana',
'age': 16, 'course': 'BCA'}
{'studentID': 1030, 'student_name': 'sakshika',
'age': 17, 'course': 'BCOM'}
{'studentID': 1040, 'student_name': 'yuga',
'age': 18, 'course': 'BBA'}
Search based on student name:
{'studentID': 1040, 'student_name': 'yuga',
'age': 18, 'course': 'BBA'} Age greater than 17:
{'studentID': 1040, 'student_name': 'yuga',
'age': 18, 'course': 'BBA'}
Age greater than or equal to 17:
{'studentID': 1030, 'student_name': 'sakshika',
'age': 17, 'course': 'BCOM'}
{'studentID': 1040, 'student_name': 'yuga',
'age': 18, 'course': 'BBA'}
Search using student ID:
{'studentID': 1020, 'student_name': 'sahana',
'age': 16, 'course': 'BCA'}
{'studentID': 1040, 'student_name': 'yuga',
'age': 18, 'course': 'BBA'}
