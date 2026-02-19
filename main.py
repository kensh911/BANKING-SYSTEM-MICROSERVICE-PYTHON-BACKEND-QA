from fastapi import FastAPI
from presentation.controllers import router

app = FastAPI(
    title="Banking System Microservice",
    description="Микросервис для получения и сохранения курсов валют",
    version="1.0.0"
)

# Подключаем наши пути (эндпоинты)
app.include_router(router)

@app.get("/")
def root():
    return {"message": "Микросервис работает! Перейдите на /docs для просмотра API."}