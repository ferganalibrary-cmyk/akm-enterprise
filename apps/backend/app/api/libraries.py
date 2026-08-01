from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import current_user, require_editor
from app.db.session import get_db
from app.models.models import Library, User
from app.schemas.schemas import LibraryCreate, LibraryOut

router = APIRouter(prefix="/libraries", tags=["libraries"])

@router.get("", response_model=list[LibraryOut])
def list_libraries(db: Session = Depends(get_db), user: User = Depends(current_user)):
    query = db.query(Library)
    if user.role not in {"super_admin", "regional_admin"} and user.library_id:
        query = query.filter(Library.id == user.library_id)
    return query.order_by(Library.name).all()

@router.post("", response_model=LibraryOut, status_code=201)
def create_library(payload: LibraryCreate, db: Session = Depends(get_db), user: User = Depends(require_editor)):
    if user.role not in {"super_admin", "regional_admin"}:
        raise HTTPException(status_code=403, detail="Faqat viloyat darajasidagi administrator")
    item = Library(**payload.model_dump())
    db.add(item); db.commit(); db.refresh(item)
    return item

@router.put("/{library_id}", response_model=LibraryOut)
def update_library(library_id: int, payload: LibraryCreate, db: Session = Depends(get_db), user: User = Depends(require_editor)):
    item = db.query(Library).filter(Library.id == library_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="AKM topilmadi")
    if user.role not in {"super_admin", "regional_admin"} and user.library_id != library_id:
        raise HTTPException(status_code=403, detail="Ruxsat yo‘q")
    for k,v in payload.model_dump().items():
        setattr(item,k,v)
    db.commit(); db.refresh(item)
    return item
