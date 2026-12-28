from fastapi import FastAPI

app = FastAPI(title="MLOps Production API")


@app.get("/health")
def health_check():
    return {"status": "healthy"}
