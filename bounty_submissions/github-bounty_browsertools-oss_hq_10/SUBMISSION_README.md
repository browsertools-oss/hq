# SUBMISSION_README.md

## O que foi implementado

- Função **extrair_passos** em `solution.py` que varre um texto markdown e devolve uma lista de dicionários contendo o número e o título de cada passo numerado.
- Utiliza apenas a biblioteca padrão (`re`).
- Tratamento de casos sem passos, retornando lista vazia.

## Como executar os testes

```bash
# Instale pytest (se ainda não estiver)
python -m pip install pytest

# Execute a suíte de testes
pytest -q
```

Os testes em `test_solution.py` cobrem:
- Extração correta de múltiplos passos.
- Contagem de passos.
- Casos limites (texto vazio, sem passos, formatação mínima).

## Como submeter o PR

1. Crie um fork do repositório original.
2. Adicione os três arquivos acima ao diretório raiz do fork.
3. Commit com mensagem clara, por exemplo `feat: extrair passos numerados do markdown`.
4. Abra um Pull Request apontando para a branch `main` do repositório original.
5. Aguarde revisão da equipe.

## Observações

- Nenhuma variável de ambiente, chave ou chamada de rede é utilizada.
- O código está totalmente documentado em Português Brasileiro.
- Compatível com Python 3.9+.
