import pytest
from solution import extrair_passos

texto_completo = """
1. **Chrome Web Store, $5 one time (issue 5).** https://chrome.google.com/webstore/devconsole, sign in, pay $5, publisher name Stayfile.
2. **Edge Add-ons, free (issue 7).** https://partner.microsoft.com/dashboard/microsoftedge, same two zips.
3. **Firefox Add-ons, free (issue 8).** https://addons.mozilla.org/developers/, the two `-firefox.zip` files.
4. **Visitor counts, free, 2 minutes (subfixer issue 58).** Cloudflare Workers & Pages, open the subfixer project.
5. **Polar (issue 5), only after 1:** your own account at https://polar.sh, a product "Stayfile Image Saver Pro".
"""

def test_extrair_passos_quantidade():
    passos = extrair_passos(texto_completo)
    assert len(passos) == 5

@pytest.mark.parametrize("texto,esperado", [
    ("", []),
    ("Sem passos aqui.", []),
    ("1. **Primeiro passo** descrição", [{"numero": 1, "titulo": "Primeiro passo"}]),
    ("2. **Segundo**\n3. **Terceiro**", [
        {"numero": 2, "titulo": "Segundo"},
        {"numero": 3, "titulo": "Terceiro"}
    ])
])
def test_extrair_passos_casos_variados(texto, esperado):
    assert extrair_passos(texto) == esperado
