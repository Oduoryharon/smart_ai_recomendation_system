from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routers import users, items, recommend, search_geoapify, debug_chroma

app = FastAPI(title="Smart AI Recommendation System")

app.include_router(users.router, prefix="/api")
app.include_router(items.router, prefix="/api")
app.include_router(recommend.router, prefix="/api")
app.include_router(search_geoapify.router, prefix="/api")
app.include_router(debug_chroma.router, prefix="/api")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
