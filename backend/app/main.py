from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="RecognizeRecall API",
    description="AI-powered active recall learning platform",
    version="0.1.0",
)

# Allow our Next.js frontend to communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to RecognizeRecall!",
        "status": "API is running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }
