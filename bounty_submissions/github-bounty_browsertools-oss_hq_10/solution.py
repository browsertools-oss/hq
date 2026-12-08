import re

def extrair_passos(texto: str) -> list[dict]:
    """Extrai os passos numerados de um texto markdown.

    Cada passo deve iniciar com um número seguido de ponto e espaço, e o
    título do passo deve estar entre **asteriscos duplos**. O retorno é uma
    lista de dicionários com as chaves ``numero`` (int) e ``titulo`` (str).

    Exemplo de linha válida::

        1. **Chrome Web Store, $5 one time (issue 5).** descrição...

    Se o texto não contiver passos, a lista retornada será vazia.
    """
    padrao = re.compile(r"^(\d+)\.\s*\*\*(.+?)\*\*", re.MULTILINE)
    passos = []
    for match in padrao.finditer(texto):
        numero = int(match.group(1))
        titulo = match.group(2).strip()
        passos.append({"numero": numero, "titulo": titulo})
    return passos

def _test_exemplo():
    texto = """1. **Chrome Web Store, $5 one time (issue 5).** detalhe
2. **Edge Add-ons, free (issue 7).** detalhe"""
    assert extrair_passos(texto) == [
        {"numero": 1, "titulo": "Chrome Web Store, $5 one time (issue 5)."},
        {"numero": 2, "titulo": "Edge Add-ons, free (issue 7)."}
    ]
