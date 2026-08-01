from app.db.session import Base, SessionLocal, engine
from app.models.models import Library, User
from app.core.security import hash_password

LIBRARIES = [
    "Farg‘ona shahar AKM","Qo‘qon shahar AKM","Marg‘ilon shahar AKM","Quvasoy shahar AKM",
    "Beshariq tuman AKM","Bog‘dod tuman AKM","Buvayda tuman AKM","Dang‘ara tuman AKM",
    "Farg‘ona tuman AKM","Furqat tuman AKM","Oltiariq tuman AKM","Qo‘shtepa tuman AKM",
    "Quva tuman AKM","Rishton tuman AKM","So‘x tuman AKM","Toshloq tuman AKM",
    "Uchko‘prik tuman AKM","O‘zbekiston tuman AKM","Yozyovon tuman AKM"
]

def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Library).count() == 0:
            db.add_all([Library(name=name) for name in LIBRARIES])
            db.commit()
        if not db.query(User).filter(User.username=="admin").first():
            db.add(User(
                full_name="Obidjon Esonaliyev", username="admin",
                password_hash=hash_password("admin123"), role="super_admin",
                active=True, must_change_password=False, job_title="Viloyat administratori"
            ))
            db.commit()
    finally:
        db.close()

if __name__ == "__main__":
    seed()
