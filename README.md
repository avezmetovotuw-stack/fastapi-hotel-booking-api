# Hotel Booking API — FastAPI Exam Project

Bu loyiha mehmonxona xonalari va bronlarni boshqarish uchun FastAPI REST API.

## Texnologiyalar

- FastAPI
- SQLAlchemy ORM
- SQLite local database
- Docker
- Pytest
- Ruff
- GitHub Actions CI/CD
- Render deploy

## Local ishga tushirish

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Brauzerda oching:

- API: http://127.0.0.1:8000
- Swagger: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health

## Docker bilan ishga tushirish

```bash
docker build -t fastapi-hotel-booking-api .
docker run -p 8000:8000 fastapi-hotel-booking-api
```

Yoki:

```bash
docker compose up --build
```

## Endpointlar

### Rooms

- `GET /api/v1/rooms/` — barcha xonalarni ko‘rish
- `POST /api/v1/rooms/` — yangi xona qo‘shish
- `GET /api/v1/rooms/{room_id}` — bitta xona ma’lumoti
- `PUT /api/v1/rooms/{room_id}` — xonani tahrirlash
- `DELETE /api/v1/rooms/{room_id}` — xonani o‘chirish

### Bookings

- `GET /api/v1/bookings/` — barcha bronlarni ko‘rish
- `POST /api/v1/bookings/` — yangi bron qilish
- `GET /api/v1/bookings/{booking_id}` — bitta bron ma’lumoti
- `PUT /api/v1/bookings/{booking_id}` — bronni tahrirlash
- `DELETE /api/v1/bookings/{booking_id}` — bronni o‘chirish

## Namuna JSON — xona qo‘shish

```json
{
  "number": "101",
  "room_type": "Deluxe",
  "price_per_night": 450000,
  "capacity": 2,
  "is_available": true
}
```

## Namuna JSON — bron qilish

```json
{
  "guest_name": "Nurbek Temirov",
  "phone": "+998901234567",
  "check_in": "2026-05-20",
  "check_out": "2026-05-22",
  "room_id": 1
}
```

## GitHub Actions CI/CD

Push qilinganda `.github/workflows/ci-cd.yml` pipeline ishlaydi:

1. Kodni yuklaydi
2. Python 3.12 o‘rnatadi
3. Dependencies o‘rnatadi
4. Ruff lint tekshiradi
5. Pytest testlarni ishlatadi
6. Docker image build qiladi
7. Agar push `main` branchga bo‘lsa, Render deploy hook orqali deploy qiladi

## Render deploy sozlash

1. GitHub repository yarating va kodni push qiling.
2. Render.com saytida yangi Web Service yarating.
3. Repositoryni ulang.
4. Runtime sifatida Docker tanlang.
5. Deploy Hook URL ni oling.
6. GitHub repository → Settings → Secrets and variables → Actions → New repository secret.
7. Secret nomi: `RENDER_DEPLOY_HOOK_URL`
8. Value: Render Deploy Hook URL.
9. Endi har pushda test, build va deploy avtomatik ishlaydi.

## Imtihonda tushuntirish uchun qisqa matn

Men FastAPI yordamida Hotel Booking API yaratdim. Bu loyiha mehmonxona xonalarini qo‘shish, ko‘rish, tahrirlash, o‘chirish va xonalarga bron yaratish vazifasini bajaradi. Database qismida SQLAlchemy ORM ishlatilgan. `rooms` jadvali xonalar ma’lumotlarini, `bookings` jadvali esa bron ma’lumotlarini saqlaydi. API endpointlar Swagger UI orqali `/docs` sahifasida test qilinadi. Loyihada testlar, Dockerfile va GitHub Actions CI/CD pipeline mavjud. Kod GitHubga push qilinganda pipeline avtomatik test qiladi, Docker build qiladi va Render serveriga deploy qiladi.


"ROOT"

Bu endpoint API ishlayotganini tekshirish uchun.
Asosiy welcome endpoint hisoblanadi.


"Health"

Bu endpoint server ishlayotganini monitoring qilish uchun.
Deploy qilinganda hosting platforma shu endpoint orqali serverni tekshiradi.

Farqi:

/           → oddiy bosh endpoint
/health     → server holatini tekshiruvchi endpoint



Loyiha Render serveriga deploy qilingan.
Docker orqali containerized qilingan.
Internet orqali ishlaydi.
Swagger documentation /docs endpoint orqali ochiladi.