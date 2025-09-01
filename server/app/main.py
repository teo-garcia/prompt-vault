from fastapi import FastAPI

app = FastAPI(title="Prompt Vault API")

@app.get("/health")
def health():
    return {"status": "ok"}
