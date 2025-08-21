from fastapi import FastAPI

from src.routes import auth

app = FastAPI(
    title="Food Calorie Detector Backend",
    version="v0",
    description="The backend app for the food calorie detector"
)

app.include_router(auth.router)
@app.get("/", tags=["health"])
async def health():
    return {"message": "Welcome to the Food Calorie Detector App"}