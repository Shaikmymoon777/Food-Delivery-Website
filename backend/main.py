from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from backend.error_handlers import http_exception_handler, validation_exception_handler
from backend.database import Base, engine
from backend.routes import accounts, sessions, user_profiles, jobs, gym_classes, in_app_notifications, bookings
from backend.integrations.outbox import mount_test_routes

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(StarletteHTTPException, http_exception_handler)

app.include_router(accounts.router)
app.include_router(sessions.router)
app.include_router(user_profiles.router)
app.include_router(jobs.router)
app.include_router(gym_classes.router)
app.include_router(in_app_notifications.router)
app.include_router(bookings.router)

mount_test_routes(app)
