from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.api.deps import current_user
from app.db.session import get_db
from app.models.models import Asset, Library, User
from app.schemas.schemas import ROLE_LABELS, RoleDashboardOut

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

@router.get("/role", response_model=RoleDashboardOut)
def role_dashboard(db: Session = Depends(get_db), user: User = Depends(current_user)):
    global_scope = user.role in {"super_admin","regional_admin"}
    library_name = user.library.name if user.library else "Farg‘ona viloyati AKMlari"
    assets_q = db.query(func.count(Asset.id))
    users_q = db.query(func.count(User.id)).filter(User.active.is_(True))
    if not global_scope and user.library_id:
        assets_q = assets_q.filter(Asset.library_id == user.library_id)
        users_q = users_q.filter(User.library_id == user.library_id)
    metrics = {
        "AKMlar": db.query(func.count(Library.id)).scalar() if global_scope else (1 if user.library_id else 0),
        "Faol foydalanuvchilar": users_q.scalar() or 0,
        "Texnikalar": assets_q.scalar() or 0,
        "O‘rtacha ball": round(db.query(func.avg(Library.score)).scalar() or 0),
    }
    permission_map = {
        "super_admin":["Barcha AKMlar","Foydalanuvchilar","Inventar","Audit","Sozlamalar"],
        "regional_admin":["Barcha AKMlar","Foydalanuvchilar","Inventar","KPI","Hisobotlar"],
        "service_head":["O‘z AKMi","Mutaxassislar","Inventar","Topshiriqlar"],
        "specialist":["O‘z AKMi","Inventar","Raqamlashtirish","Nosozliklar"],
        "viewer":["Ko‘rish","Dashboard","Hisobotlar"],
    }
    return RoleDashboardOut(
        role=user.role, role_label=ROLE_LABELS.get(user.role,user.role),
        title=f"{ROLE_LABELS.get(user.role,user.role)} paneli",
        subtitle=library_name, metrics=metrics,
        permissions=permission_map.get(user.role,[])
    )
