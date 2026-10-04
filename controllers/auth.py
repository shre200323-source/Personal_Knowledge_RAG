from fastapi import Depends,HTTPException
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from jose import jwt , JWTError
from config import SECRET_KEY,ALGORITHM

security=HTTPBearer()
def get_current_user(
        credentials:HTTPAuthorizationCredentials=Depends(security)
):
    token=credentials.credentials
    try:
        payload=jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        user_id=payload.get("sub")
        department=payload.get("department")

        if user_id is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )
        return {
            "user_id":user_id,
            "department":department
        }
    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )