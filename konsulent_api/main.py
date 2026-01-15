from fastapi import FastAPI

app = FastAPI()

@app.get("/konsulenter")
def get_konsulenter():
    return [
        {
            "id": 1,
            "navn": "Anna K.",
            "ferdigheter": ["python", "backend"],
            "belastning_prosent": 40
        },
        {
            "id": 2,
            "navn": "Leo T.",
            "ferdigheter": ["python", "devops"],
            "belastning_prosent": 20
        },
        {
            "id": 3,
            "navn": "Maria S.",
            "ferdigheter": ["frontend", "react"],
            "belastning_prosent": 70
        },
        {
            "id": 4,
            "navn": "Ola N.",
            "ferdigheter": ["java", "backend"],
            "belastning_prosent": 50
        }
    ]