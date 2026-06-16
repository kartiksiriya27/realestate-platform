from fastapi import FastAPI

app = FastAPI(
    title="Real Estate API Gateway",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {
        "service": "Real Estate Platform",
        "version": "1.0.0"
    }
