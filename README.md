# Urna de Votação - APS 1S

Aplicação web para votação de clubes com criptografia e desencriptografia de ponta a ponta, ranking de votos e interface simples com autocomplete.

## Funcionalidades
- Registro de voto com criptografia simples e persistência via GitHub API.
- Desencriptação e contagem de votos para exibir ranking.
- Autocomplete de times e cores por time na interface.
- Fluxo de agradecimento e bloqueio de voto repetido por sessão.

## Tecnologias
- Python + Flask

## Como rodar
1) Instale as dependências:
```bash
pip install -r requirements.txt
```

2) Configure o token do GitHub (NÃO commitar):
```bash
$env:GITHUB_TOKEN="seu_token_aqui"
```

3) Ajuste o repositório de destino em `Urna de Votação - APS 1S/urna.py`:
- `REPO_OWNER`
- `REPO_NAME`
- `FILE_PATH`

4) Inicie o servidor:
```bash
python app.py
```

## Estrutura principal
- `app.py`: rotas e interface Flask.
- `urna.py`: registra voto e envia para o GitHub.
- `criptografia_votos.py`: gera a chave e criptografa o voto.
- `desencriptografia_votos.py`: lê e conta votos descriptografados.
- `autocompletar.py` / `cores_times.py`: dados auxiliares da interface.

## Observações
- Não publique dados reais de votos ou tokens.
- O arquivo `criptografia_votos.txt` pode conter dados sensíveis e deve ficar fora do repositório.
