from fastapi import FastAPI
from app.schemas.route_metric import router
from app.database import check_database_connection

app = FastAPI(
    title="Infrastructure Monitoring System",
    version="1.0.0"
)
# Register the metrics router with the main FastAPI application.
# All API endpoints defined inside this router become available here.
app.include_router(router)

@app.get("/")
def home():
    """
    Method:GET
    Returns:
        A success message indicating that the API is running.
    return {
        "message": "Infrastructure Monitoring API is running",
        "status": "success"}
    """

@app.get("/health")
def health_check():
    """
    Purpose: Checks whether the application can communicate with MongoDB.
    Method: GET
    Returns: Healthy: MongoDB connection is successful.
    """    
    try:
        check_database_connection()
        return {
            "status": "healthy",
            "database": "connected"
        }
    except Exception:
        return {
            "status": "unhealthy",
            "database": "disconnected"
        }