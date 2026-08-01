# AKM Enterprise

Farg‘ona viloyatidagi tuman va shahar axborot-kutubxona markazlari uchun yagona raqamli boshqaruv platformasi.

## Birinchi ishchi versiya

- JWT login
- RBAC rollar
- Super Admin, Viloyat Admin, Xizmat rahbari, Mutaxassis, Kuzatuvchi
- Har bir rol uchun alohida dashboard
- Foydalanuvchilar boshqaruvi
- AKM elektron pasportlari
- Inventar boshqaruvi
- PostgreSQL
- Docker Compose
- React + TypeScript
- FastAPI
- GitHub Actions CI

## Lokal ishga tushirish

### Docker bilan

```powershell
copy .env.example .env
docker compose up --build
```

Brauzer:
- Frontend: http://localhost
- API docs: http://localhost:8000/docs

### Docker'siz

Backend:

```powershell
cd apps/backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
copy .env.example .env
python -m app.db.seed
python run.py
```

Frontend:

```powershell
cd apps/frontend
npm install
npm run dev
```

Brauzer: http://localhost:5173

## Dastlabki login

```text
admin
admin123
```

## GitHub

```powershell
git init
git branch -M main
git add .
git commit -m "feat: initialize AKM Enterprise"
git remote add origin https://github.com/ferganalibrary-cmyk/akm-enterprise.git
git push -u origin main
```
