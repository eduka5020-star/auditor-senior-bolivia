from fastapi import FastAPI
import logging

app = FastAPI(title="AUDITOR SENIOR BOLIVIA", version="1.0.0-beta")

@app.get("/")
async def root():
    return {"name": "AUDITOR SENIOR BOLIVIA", "status": "running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)