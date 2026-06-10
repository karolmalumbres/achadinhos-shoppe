from fastapi import FastAPI, Request, UploadFile, File
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

from services.ai import gerar_texto

import csv
import io

app = FastAPI()

from fastapi.staticfiles import StaticFiles

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"request": request}
    )


@app.post("/gerar", response_class=HTMLResponse)
async def gerar(
    request: Request,
    arquivo: UploadFile = File(...)
):

    conteudo = await arquivo.read()

    texto_csv = conteudo.decode("utf-8")

    reader = csv.DictReader(io.StringIO(texto_csv))

    resultados = []

    for linha in reader:

        produto = {
            "nome": linha["Item Name"],
            "preco": linha["Price"],
            "link": linha["Offer Link"]
        }

        texto = gerar_texto(produto)

        resultados.append(texto)

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "resultados": resultados
        }
    )