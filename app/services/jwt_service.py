# from datetime import datetime, timedelta
# from jose import jwt

# SECRET_KEY = "CHANGE_THIS_SECRET"
# ALGORITHM = "HS256"
# ACCESS_TOKEN_EXPIRE_MINUTES = 60

# def create_access_token(data: dict):
#     to_encode = data.copy()
#     expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
#     to_encode.update({"exp": expire})
#     return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
# from datetime import datetime, timedelta
# from jose import jwt

# # Use a strong secret key in production!
# SECRET_KEY = "CHANGE_THIS_SECRET"
# ALGORITHM = "HS256"
# ACCESS_TOKEN_EXPIRE_MINUTES = 60

# def create_access_token(user_id: str):
#     """
#     Create a JWT access token for a user.
    
#     Args:
#         user_id (str): Unique identifier of the user (e.g., email or database id)
    
#     Returns:
#         str: JWT token
#     """
#     to_encode = {"sub": user_id}  # standard claim for subject
#     expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
#     to_encode.update({"exp": expire})
#     token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
#     return token

from datetime import datetime, timedelta
from typing import Optional
from jose import jwt

# Use a strong secret key in production!
SECRET_KEY = "CHANGE_THIS_SECRET"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

def create_access_token(user_id: str, expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a JWT access token for a user.

    Args:
        user_id (str): Unique identifier of the user (e.g., email or database id)
        expires_delta (Optional[timedelta]): Optional custom expiration time for the token.
    
    Returns:
        str: JWT token
    """
    to_encode = {"sub": user_id}  # standard claim for subject
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token