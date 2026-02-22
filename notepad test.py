from jose import jwt

SECRET_KEY = "SECRET123"
ALGORITHM = "HS256"

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ0ZXN0QGdtYWlsLmNvbSIsImV4cCI6MTc2NjQxNDIwMH0.94gSpUUQR7-CHztnB7ViyTE7cePHzbshlmoCHX6rwXo"
payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
print(payload)