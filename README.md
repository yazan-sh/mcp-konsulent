# MCP Konsulent-løsning
Dette prosjektet er en MCP-lignende løsning for konsulent-staffing.

Det består av to mikrotjenester bygget med Python/FastAPI:

- `konsulent-api` – returnerer en hardkodet liste med konsulenter
- `llm-verktøy-api` – henter data, filtrerer dem og returnerer et menneskeleselig sammendrag

## Kjøring

```bash
docker compose up --build

###Test i nettleser: http://localhost:8002/tilgjengelige-konsulenter/sammendrag?min_tilgjengelighet_prosent=50&påkrevd_ferdighet=python

####
