from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import current_user, require_editor
from app.db.session import get_db
from app.models.models import Asset, Library, User
from app.schemas.schemas import AssetCreate, AssetOut

router = APIRouter(prefix="/assets", tags=["assets"])

def serialize(item: Asset) -> AssetOut:
    return AssetOut(**{c.name:getattr(item,c.name) for c in item.__table__.columns}, library_name=item.library.name)

@router.get("", response_model=list[AssetOut])
def list_assets(db: Session = Depends(get_db), user: User = Depends(current_user)):
    query = db.query(Asset)
    if user.role not in {"super_admin","regional_admin"} and user.library_id:
        query = query.filter(Asset.library_id == user.library_id)
    return [serialize(x) for x in query.order_by(Asset.id.desc()).all()]

@router.post("", response_model=AssetOut, status_code=201)
def create_asset(payload: AssetCreate, db: Session = Depends(get_db), user: User = Depends(require_editor)):
    if user.role not in {"super_admin","regional_admin"} and user.library_id != payload.library_id:
        raise HTTPException(status_code=403, detail="Faqat o‘z AKM inventarini kiriting")
    if not db.query(Library).filter(Library.id == payload.library_id).first():
        raise HTTPException(status_code=404, detail="AKM topilmadi")
    item = Asset(**payload.model_dump(), created_at=datetime.now().isoformat(timespec="seconds"))
    db.add(item); db.commit(); db.refresh(item)
    return serialize(item)
