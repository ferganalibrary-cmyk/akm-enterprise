from pydantic import BaseModel, ConfigDict, Field

ROLE_LABELS = {
    "super_admin": "Super Admin",
    "regional_admin": "Viloyat administratori",
    "service_head": "AKT xizmat rahbari",
    "specialist": "AKT mutaxassisi",
    "viewer": "Direktor / kuzatuvchi",
}

class LoginIn(BaseModel):
    username: str
    password: str

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: int
    full_name: str
    username: str
    role: str
    role_label: str
    library_id: int | None = None
    library_name: str = ""
    must_change_password: bool = False

class LibraryBase(BaseModel):
    name: str
    region_type: str = "Tuman"
    director: str = ""
    ict_head: str = ""
    ict_specialist: str = ""
    phone: str = ""
    email: str = ""
    address: str = ""
    website: str = ""
    telegram: str = ""
    internet_provider: str = ""
    internet_speed: str = ""
    status: str = "Ogohlantirish"
    score: int = 70

class LibraryCreate(LibraryBase):
    pass

class LibraryOut(LibraryBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class UserBase(BaseModel):
    full_name: str
    username: str
    role: str = "specialist"
    active: bool = True
    library_id: int | None = None
    phone: str = ""
    email: str = ""
    job_title: str = ""
    must_change_password: bool = True

class UserCreate(UserBase):
    password: str = Field(min_length=6)

class UserOut(UserBase):
    id: int
    role_label: str
    library_name: str = ""
    created_at: str = ""
    model_config = ConfigDict(from_attributes=True)

class AssetBase(BaseModel):
    library_id: int
    category: str
    name: str
    brand: str = ""
    model: str = ""
    inventory_number: str
    serial_number: str = ""
    condition: str = "Ishlaydi"
    lifecycle_status: str = "Foydalanishda"
    room: str = ""
    responsible_person: str = ""
    ip_address: str = ""
    specifications: str = ""

class AssetCreate(AssetBase):
    pass

class AssetOut(AssetBase):
    id: int
    created_at: str = ""
    library_name: str = ""
    model_config = ConfigDict(from_attributes=True)

class RoleDashboardOut(BaseModel):
    role: str
    role_label: str
    title: str
    subtitle: str
    metrics: dict[str, int | float | str]
    permissions: list[str]
