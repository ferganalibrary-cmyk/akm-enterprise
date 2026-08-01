from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session
from app.core.config import settings
from app.core.security import ALGORITHM
from app.db.session import get_db
from app.models.models import User

bearer = HTTPBearer()
GLOBAL_ROLES = {"super_admin", "regional_admin"}

def current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer),
    db: Session = Depends(get_db),
) -> User:
    try:
        payload = jwt.decode(credentials.credentials, settings.secret_key, algorithms=[ALGORITHM])
        username = payload.get("sub")
    except JWTError as exc:
        raise HTTPException(status_code=401, detail="Token yaroqsiz") from exc
    user = db.query(User).filter(User.username == username, User.active.is_(True)).first()
    if not user:
        raise HTTPException(status_code=401, detail="Foydalanuvchi topilmadi")
    return user

def require_global_admin(user: User = Depends(current_user)) -> User:
    if user.role not in GLOBAL_ROLES:
        raise HTTPException(status_code=403, detail="Ruxsat yo‘q")
    return user

def require_manager(user: User = Depends(current_user)) -> User:
    if user.role not in GLOBAL_ROLES | {"service_head"}:
        raise HTTPException(status_code=403, detail="Ruxsat yo‘q")
    return user

def require_editor(user: User = Depends(current_user)) -> User:
    if user.role == "viewer":
        raise HTTPException(status_code=403, detail="Kuzatuvchi tahrirlay olmaydi")
    return user
