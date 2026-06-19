from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi

from routes.users import router as user_router
from routes.documents import router as doc_router
from routes.signatures import router as sign_router

from database import Base, engine

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI()


# Swagger JWT Authorization
def custom_openapi():

    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title="Document Signature API",
        version="1.0.0",
        description="JWT Authentication Enabled",
        routes=app.routes,
    )

    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT"
        }
    }

    # Apply security to all endpoints
    for path in openapi_schema["paths"]:
        for method in openapi_schema["paths"][path]:
            openapi_schema["paths"][path][method]["security"] = [
                {"BearerAuth": []}
            ]

    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi


# Register Routers
app.include_router(
    user_router,
    prefix="/api/users"
)

app.include_router(
    doc_router,
    prefix="/api/docs"
)

app.include_router(
    sign_router,
    prefix="/api/signatures"
)


# Root Endpoint
@app.get("/")
def root():
    return {
        "message": "Document Signature App"
    }