import requests
url = "http://127.0.0.1:5000/Students"
student ={
        "Student ID" : 106,
        "Name" :"Jamal",
        "Age" : 15,
        "Department" : "Criminal Arts",
        "GPA" : 1.8
        }
response = requests.post(url,json = student)
print(response.status_code)
print(response.json())


