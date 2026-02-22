# # from fastapi import Depends, HTTPException
# # from fastapi.security import OAuth2PasswordBearer
# # from jose import jwt

# # oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

# # SECRET_KEY = "CHANGE_THIS_SECRET"
# # ALGORITHM = "HS256"

# # def get_current_user(token: str = Depends(oauth2_scheme)):
# #     try:
# #         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
# #         return payload["sub"]
# #     except:
# #         raise HTTPException(status_code=401, detail="Invalid token")

# from fastapi import Depends, HTTPException
# from fastapi.security import OAuth2PasswordBearer
# from jose import jwt
# from sqlalchemy.orm import Session
# from app.models.database import SessionLocal
# from app.models.user_model import User

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")
# SECRET_KEY = "SECRET123"
# ALGORITHM = "HS256"

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         email = payload.get("sub")
#         if not email:
#             raise HTTPException(status_code=401, detail="Invalid token")
#         user = db.query(User).filter(User.email == email).first()
#         if not user:
#             raise HTTPException(status_code=401, detail="User not found")
#         return user  # Return full SQLAlchemy User object
#     except:
#         raise HTTPException(status_code=401, detail="Invalid token")

# from fastapi import Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordBearer
# from jose import jwt, JWTError
# from sqlalchemy.orm import Session
# from app.models.database import SessionLocal
# from app.models.user_model import User

# # OAuth2 scheme for Bearer token
# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

# # JWT settings
# SECRET_KEY = "SECRET123"
# ALGORITHM = "HS256"

# # Database session dependency
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# # Current user dependency
# def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
#     """
#     Decode JWT token and return the corresponding user object.
#     Raises 401 if token is invalid or user not found.
#     """
#     credentials_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail="Could not validate credentials",
#         headers={"WWW-Authenticate": "Bearer"},
#     )

#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         email: str = payload.get("sub")
#         if not email:
#             raise credentials_exception
#     except JWTError:
#         raise credentials_exception

#     user = db.query(User).filter(User.email == email).first()
#     if not user:
#         raise credentials_exception

#     return user

# from fastapi import Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordBearer
# from jose import jwt, JWTError, ExpiredSignatureError
# from sqlalchemy.orm import Session
# from app.models.database import SessionLocal
# from app.models.user_model import User

# # ---------------- OAuth2 & JWT Settings ----------------
# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")
# SECRET_KEY = "SECRET123"  # change in production
# ALGORITHM = "HS256"

# # ---------------- Database Dependency ----------------
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# # ---------------- Current User Dependency ----------------
# def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
#     """
#     Decode JWT token and return the corresponding User object.
#     Raises 401 Unauthorized if token is invalid, expired, or user not found.
#     """
#     credentials_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail="Could not validate credentials",
#         headers={"WWW-Authenticate": "Bearer"},
#     )

#     try:
#         # Decode token
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         email: str = payload.get("sub")
#         if not email:
#             raise credentials_exception
#     except ExpiredSignatureError:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Token expired",
#             headers={"WWW-Authenticate": "Bearer"},
#         )
#     except JWTError:
#         raise credentials_exception

#     # Fetch user from DB
#     user = db.query(User).filter(User.email == email).first()
#     if not user:
#         raise credentials_exception

#     return user

