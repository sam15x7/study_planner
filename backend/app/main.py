from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .routers import auth, users, subjects, topics, exams, availability, study_session, schedule


# Create the FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    # Expose the authorization header to allow frontend to access JWT tokens
    expose_headers=["Access-Control-Allow-Origin"]
)

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(subjects.router, prefix="/subjects", tags=["Subjects"])
app.include_router(topics.router, prefix="/topics", tags=["Topics"])
app.include_router(exams.router, prefix="/exams", tags=["Exams"])
app.include_router(availability.router, prefix="/availability", tags=["Availability"])
app.include_router(study_session.router, prefix="/study-sessions", tags=["Study Sessions"])
app.include_router(schedule.router, prefix="/schedule", tags=["Schedule"])


@app.get("/")
def read_root():
    return {"message": "Smart Study Planner API", "version": settings.app_version}


@app.get("/health")
def health_check():
    return {"status": "healthy"}