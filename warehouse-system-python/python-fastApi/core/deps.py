from typing import Generator, Optional
from fastapi import Depends, Header
from sqlalchemy.orm import Session
from db.database import get_db
from core.security import verify_token
from core.exceptions import TokenException
from models.admin import Admin

def get_current_admin(
    db: Session = Depends(get_db),
    authorization: Optional[str] = Header(None)
) -> Admin:
    if not authorization:
        raise TokenException()
    
    token = authorization.split(" ")[-1]
    payload = verify_token(token)
    if not payload:
        raise TokenException()
    
    admin_id = payload.get("sub")
    if not admin_id:
        raise TokenException()
    
    admin = db.query(Admin).filter(Admin.id == admin_id).first()
    if not admin:
        raise TokenException()
    
    return admin