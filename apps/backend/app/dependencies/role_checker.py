from fastapi import Depends, HTTPException
from app.dependencies.auth import get_current_user


def require_admin(current_user = Depends(get_current_user)):

    if current_user.role != "ADMIN":
        raise HTTPException(
            status_code=403,
            detail="Only admin can perform this action"
        )

    return current_user