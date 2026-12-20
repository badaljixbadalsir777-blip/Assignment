import requests
url = " http://127.0.0.1:5000/Students"
response = requests.get(url)
students = response.json()
print(students)
import pandas as pd
df = pd.DataFrame(students)
print(df)
