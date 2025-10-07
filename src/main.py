import uvicorn
from fastapi import FastAPI
from settings import Settings

settings = Settings()
app = FastAPI()

@app.get("/hello")
def hello():
    return "Hello World!"

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.api_reload
    )