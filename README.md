# Smart Study Planner

A production-quality web application to help students create smart, balanced study schedules and track progress. Built with modern full-stack technologies for a professional portfolio.

## 🚀 Features

- ✅ User authentication (JWT-based)
- ✅ Subject & topic management
- ✅ Exam deadline planning with priority weights
- ✅ Weekly availability & constraints (max hours, breaks)
- 🔮 Smart study plan generation algorithm
- 📊 Progress tracking & completion analytics
- 📱 Modern, responsive UI with Tailwind CSS & React
- 📈 Interactive dashboard and visualizations

## 🛠 Tech Stack

**Backend:**  
- Python 3.11+  
- FastAPI (asynchronous web framework)  
- SQLAlchemy / SQLModel (ORM)  
- JWT Authentication (access & refresh tokens)  
- Pydantic (request/response validation)  
- Uvicorn (ASGI server)  

**Frontend:**  
- React + TypeScript  
- Vite (build tool)  
- Tailwind CSS (styling)  
- React Query (state & API management)  
- React Router (navigation)  

**Dev & Tooling:**  
- Monorepo structure  
- `pip` + `requirements.txt` (backend)  
- `npm` (frontend)  
- Git-friendly `.gitignore`  
- Docker Compose (optional deployment setup)

## 📁 Project Structure

```
/smart-study-planner/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── security.py
│   │   │   └── database.py
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── subject.py
│   │   │   ├── topic.py
│   │   │   ├── exam.py
│   │   │   ├── availability.py
│   │   │   └── study_session.py
│   │   ├── schemas/
│   │   │   ├── user.py
│   │   │   ├── subject.py
│   │   │   ├── topic.py
│   │   │   ├── exam.py
│   │   │   ├── availability.py
│   │   │   └── session.py
│   │   ├── routers/
│   │   │   ├── auth.py
│   │   │   ├── subjects.py
│   │   │   ├── topics.py
│   │   │   ├── exams.py
│   │   │   ├── availability.py
│   │   │   ├── schedule.py
│   │   │   └── progress.py
│   │   ├── services/
│   │   │   ├── auth_service.py
│   │   │   ├── scheduler.py
│   │   │   └── progress_tracker.py
│   │   ├── db/
│   │   │   ├── database.py
│   │   │   └── migrations/
│   │   └── tests/
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── features/
│   │   ├── hooks/
│   │   ├── api/
│   │   ├── styles/
│   │   └── App.tsx
│   ├── public/
│   ├── index.html
│   ├── package.json
│   └── vite.config.ts
├── README.md
├── LICENSE
├── .gitignore
└── docker-compose.yml
```

## 📌 Setup Instructions

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: venv\\Scripts\\activate  # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

> Access API at `http://localhost:8000/docs` (Swagger UI)

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

> Access frontend at `http://localhost:5173`

### Environment Variables

Create `.env` in `backend/`:
```
SECRET_KEY=your-super-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite:///./test.db
```

## 🧪 Testing

Run backend tests:
```bash
cd backend
pytest tests/
```

## 🖼 Screenshots (Placeholders)

- `docs/screenshots/login.png`
- `docs/screenshots/dashboard.png`
- `docs/screenshots/schedule.png`
- `docs/screenshots/analytics.png`

## 📄 License

MIT License – see `LICENSE` file.

## 🛠 Future Improvements

1. **Mobile app** using React Native or Flutter  
2. **Email/SMS reminders** for upcoming sessions  
3. **AI-powered difficulty prediction** based on past performance  
4. **Integration with calendar apps** (Google Calendar, Outlook)  
5. **Study streaks & gamification** (badges, rewards)

---

*Build your future. Study smarter.*