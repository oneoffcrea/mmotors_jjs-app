from fastapi import FastAPI

app = FastAPI()  # on crée l'application

@app.get("/")
def hello():  # c'est qu'on appelle une route, ici la route racine
    return {"message": "Hello World"}  # On retourne un dictionnaire qui sera converti en JSON automatiquement par FastAPI