# Charul Projects — Backend API

Custom Django REST API backend built specifically for the [Charul Projects](https://charul-project.vercel.app/) Next.js web application.

---

## 🏗️ Architecture & Technology Stack

- **Framework**: Python 3.13 / Django 5.2 & Django REST Framework (DRF)
- **Database**: SQLite 3 (ready for zero-effort PostgreSQL migration)
- **CORS**: `django-cors-headers` configured for Vercel production & localhost dev
- **Filtering & Search**: `django-filter`
- **Media & Images**: `Pillow` for handling project photography
- **Environment**: `python-dotenv` for 12-factor configuration

---

## 📁 Backend Directory Structure

```
backend/
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py           # Django & DRF settings, CORS, media configuration
│   ├── urls.py               # Root URL router & media serving
│   └── wsgi.py
├── core/
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py  # Management command to seed exact live site content
│   ├── migrations/           # Database migration files
│   ├── admin.py              # Custom Django Admin configuration
│   ├── apps.py               # App configuration
│   ├── models.py             # Service, Project, ProcessStep, Testimonial, CompanyStat, ContactInquiry
│   ├── permissions.py        # Custom permission classes
│   ├── serializers.py        # DRF serializers with absolute image URL builders
│   ├── tests.py              # Automated test suite (20 test cases)
│   ├── urls.py               # API routing (/api/...)
│   └── views.py              # Generic API views with active filters and ordering
├── media/
│   └── projects/             # Media upload directory
├── .env.example              # Template environment variables
├── .env                      # Local environment configuration
├── db.sqlite3                # SQLite database
├── manage.py                 # Django CLI tool
├── README.md                 # Complete documentation
└── requirements.txt          # Python dependencies
```

---

## 🚀 Setup & Installation (Windows PowerShell / CMD)

### 1. Create & Activate Virtual Environment
```powershell
# Navigate into backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate on Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# (Or on Windows CMD)
# venv\Scripts\activate.bat
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Copy `.env.example` to `.env`:
```powershell
copy .env.example .env
```
Default `.env` contents:
```env
SECRET_KEY=django-insecure-charul-projects-dev-key-change-in-production-12345
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,.vercel.app,testserver
CORS_ALLOWED_ORIGINS=https://charul-project.vercel.app,http://localhost:3000,http://127.0.0.1:3000
```

### 4. Run Migrations
```powershell
python manage.py makemigrations
python manage.py migrate
```

### 5. Seed Initial Data
Populate the database with all services, stats, process steps, testimonials, and projects matching the live website:
```powershell
python manage.py seed_data
```

### 6. Create Superuser (Admin Access)
```powershell
python manage.py createsuperuser
```
Follow prompts to enter username, email, and password.

### 7. Start the Development Server
```powershell
python manage.py runserver
```
Backend API will be accessible at: `http://127.0.0.1:8000/`

---

## 🛡️ Django Admin Portal

- **URL**: `http://127.0.0.1:8000/admin/`
- **Manageable Content**:
  - **Services**: Turnkey Projects, Management Consultancy, Construction Management, General Contracting.
  - **Projects**: Dr. Shah Hospital, Lava Cast Works, Sai Residency, York Winery, Patilwadi Estate (manage slugs, images, categories, display order, featured status).
  - **Process Stages**: 9 stages with step numbers, descriptions, and display orders.
  - **Company Statistics**: 20+ Years on site, 150+ Projects delivered, 5 Sectors served, 100% Repeat-client intent.
  - **Testimonials**: Manage client testimonials with live quote previews.
  - **Contact Inquiries**: Review incoming contact submissions, filter by status (`NEW`, `CONTACTED`, `CLOSED`), search by name/email/phone/message. Contact inquiries cannot be manually created in Admin (they originate from the API).

---

## 📡 REST API Reference

All public `GET` endpoints return only active (`is_active=True`) records ordered by `display_order`.

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` or `/api/` | API Root / Status & Directory of available endpoints |
| `GET` | `/api/services/` | List all active services |
| `GET` | `/api/projects/` | List all active projects (supports `?category=`, `?is_featured=true`, `?search=`) |
| `GET` | `/api/projects/<slug_or_id>/` | Retrieve project detail by slug (e.g. `dr-shah-hospital`) or numeric ID |
| `GET` | `/api/process/` | List all 9 active process steps |
| `GET` | `/api/testimonials/` | List active client testimonials |
| `GET` | `/api/stats/` | List active company statistics |
| `POST` | `/api/contact/` | Submit a contact form inquiry |

### Security Note on Contact Inquiries
`GET /api/contact/` returns **`405 Method Not Allowed`**. Public visitors cannot read or list contact inquiries. All inquiries are securely viewed and triaged only through the Django Admin portal.

---

## 🧪 Automated Testing

To run the automated test suite:
```powershell
python manage.py test core
```
**Coverage**:
- Model instantiation and string representations
- Active vs. inactive record filtering
- Ordering by `display_order`
- Project slug & ID retrieval
- Category query filtering and keyword search
- Contact inquiry creation validation (valid email, required fields)
- Unauthorized public access rejection (`GET /api/contact/` -> 405)
- API Root index and endpoint discovery

---

## 🔌 Frontend Integration Guide (Next.js)

The existing Next.js frontend deployed at `https://charul-project.vercel.app` can connect to this Django backend via an environment variable.

### 1. Environment Variable
In the frontend `.env.local` (or Vercel Environment Settings):
```env
NEXT_PUBLIC_API_URL=https://your-django-backend-domain.com/api
# Or for local development:
# NEXT_PUBLIC_API_URL=http://127.0.0.1:8000/api
```

### 2. Sample Frontend Fetch Patterns

#### Fetching Services
```typescript
const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/services/`, {
  next: { revalidate: 3600 } // or { cache: 'no-store' }
});
const services = await res.json();
```

#### Fetching Projects
```typescript
const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/projects/`, {
  next: { revalidate: 3600 }
});
const projects = await res.json();
```

#### Submitting Contact Form
```typescript
const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/contact/`, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    name: formData.name,
    email: formData.email,
    phone: formData.phone,
    company: formData.company,
    message: formData.message,
  }),
});

if (response.ok) {
  // Inquiry submitted successfully
} else {
  const errors = await response.json();
  // Handle field errors (e.g. invalid email)
}
```

---

## 🚀 Production Deployment Checklist

1. Set `DEBUG=False` in production `.env`.
2. Generate a secure `SECRET_KEY`.
3. Add production domain(s) to `ALLOWED_HOSTS`.
4. Set `CORS_ALLOWED_ORIGINS` to `https://charul-project.vercel.app` (and any custom domain).
5. For PostgreSQL swap, update `DATABASES` in `config/settings.py` or use `dj-database-url`.
6. Run `python manage.py collectstatic` for serving static assets.
7. Serve media files using AWS S3, Cloudinary, or Nginx storage.
