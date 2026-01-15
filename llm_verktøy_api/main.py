from fastapi import FastAPI, Query
import httpx

app = FastAPI()

KONSULENT_API_URL = "http://konsulent-api:8000/konsulenter"

@app.get("/tilgjengelige-konsulenter/sammendrag")
async def tilgjengelige_konsulenter(
    min_tilgjengelighet_prosent: int = Query(...),
    påkrevd_ferdighet: str = Query(...)
):
    async with httpx.AsyncClient() as client:
        response = await client.get(KONSULENT_API_URL)
        konsulenter = response.json()

    matchende = []

    for k in konsulenter:
        tilgjengelighet = 100 - k["belastning_prosent"]

        har_ferdighet = påkrevd_ferdighet.lower() in [
            f.lower() for f in k["ferdigheter"]
        ]

        if tilgjengelighet >= min_tilgjengelighet_prosent and har_ferdighet:
            matchende.append((k["navn"], tilgjengelighet))

    if not matchende:
        return {
            "sammendrag": f"Fant ingen konsulenter med minst {min_tilgjengelighet_prosent}% tilgjengelighet og ferdigheten '{påkrevd_ferdighet}'."
        }

    deler = [
        f"{navn} har {tilgjengelighet}% tilgjengelighet"
        for navn, tilgjengelighet in matchende
    ]

    tekst = (
        f"Fant {len(matchende)} konsulenter med minst "
        f"{min_tilgjengelighet_prosent}% tilgjengelighet og ferdigheten "
        f"'{påkrevd_ferdighet}'. "
        + ". ".join(deler)
        + "."
    )

    return {"sammendrag": tekst}