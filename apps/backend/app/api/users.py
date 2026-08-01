from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.api.deps import current_user, require_manager
from app.core.security import hash_password
from app.db.session import get_db
from app.models.models import Library, User
from app.schemas.schemas import ROLE_LABELS, UserCreate, UserOut

router = APIRouter(prefix="/users", tags=["users"])

def serialize(item: User) -> UserOut:
    return UserOut(
        id=item.id, full_name=item.full_name, username=item.username, role=item.role,
        role_label=ROLE_LABELS.get(item.role,item.role), active=item.active,
        library_id=item.library_id, library_name=item.library.name if item.library else "",
        phone=item.phone, email=item.email, job_title=item.job_title,
        must_change_password=item.must_change_password, created_at=item.created_at
    )

@router.get("", response_model=list[UserOut])
def list_users(db: Session = Depends(get_db), manager: User = Depends(require_manager)):
    query = db.query(User)
    if manager.role == "service_head":
        query = query.filter(User.library_id == manager.library_id)
    return [serialize(x) for x in query.order_by(User.full_name).all()]

@router.post("", response_model=UserOut, status_code=201)
def create_user(payload: UserCreate, db: Session = Depends(get_db), manager: User = Depends(require_manager)):
    if manager.role == "service_head":
        if payload.library_id != manager.library_id or payload.role not in {"specialist","viewer"}:
            raise HTTPException(status_code=403, detail="Faqat o‘z AKM mutaxassisi yoki kuzatuvchisini yarating")
    if db.query(User).filter(func.lower(User.username) == payload.username.lower()).first():
        raise HTTPException(status_code=409, detail="Bu login band")
    if payload.library_id and not db.query(Library).filter(Library.id == payload.library_id).first():
        raise HTTPException(status_code=404, detail="AKM topilmadi")
    item = User(
        full_name=payload.full_name, username=payload.username.lower(),
        password_hash=hash_password(payload.password), role=payload.role,
        active=payload.active, library_id=payload.library_id, phone=payload.phone,
        email=payload.email, job_title=payload.job_title,
        must_change_password=payload.must_change_password,
        created_at=datetime.now().isoformat(timespec="seconds"),
    )
    db.add(item); db.commit(); db.refresh(item)
    return serialize(item)
