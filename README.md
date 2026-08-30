# Urna de Votação — APS 1º Semestre

> First-semester coursework (2024). A small Flask voting app, kept public as a
> record of where I started. See "Estado do projeto" for known limitations.

Aplicação web de votação em clubes de futebol, feita como projeto final da APS do
1º semestre de Ciência da Computação.

## Estado do projeto

Mantenho este repositório público porque ele marca o meu ponto de partida, não
porque represente meu trabalho atual. Duas limitações conhecidas:

- **Os templates HTML não estão versionados.** `app.py` referencia
  `templates/index.html` e `templates/agradecimento.html`, que nunca foram
  commitados. O servidor sobe, mas as rotas falham com `TemplateNotFound`.
- **A cifra implementada não é criptografia.** Ver a seção abaixo.

## Sobre a cifra

`criptografia_votos.py` implementa uma **cifra de substituição por deslocamento
fixo**, no estilo da cifra de César: cada caractere é somado a uma chave numérica
única e constante, derivada de uma senha por um hash não-criptográfico
(multiplicador 31, o mesmo padrão do `String.hashCode` do Java).

Isso **não é criptografia segura**, e a versão anterior deste README a descrevia
incorretamente como "criptografia de ponta a ponta". Não é:

- a chave é global e fixa — não há duas pontas nem troca de chaves, então o termo
  ponta a ponta não se aplica;
- o esquema é monoalfabético, quebrável por análise de frequência sem a chave;
- a derivação da chave usa um hash comum, não uma KDF.

Foi um exercício didático de manipulação de strings e bytes. Para uso real, o
caminho seria `cryptography.fernet` ou AES-GCM, com a chave derivada por
Argon2id ou PBKDF2.

A semente da chave é lida de `URNA_CIPHER_SEED` e não fica mais no código.

## Funcionalidades

- Registro de voto com a cifra acima e persistência via API do GitHub
- Contagem e ranking dos votos decifrados
- Autocomplete de times e cores por time na interface
- Bloqueio de voto repetido por sessão

## Tecnologias

Python · Flask · requests

## Como rodar

> Requer que você crie os templates ausentes — ver "Estado do projeto".

```bash
pip install -r requirements.txt

export URNA_CIPHER_SEED="uma-semente-qualquer"
export GITHUB_TOKEN="seu_token"      # nunca commite o token

python app.py
```

Ajuste `REPO_OWNER`, `REPO_NAME` e `FILE_PATH` em `urna.py` antes de rodar.

## Estrutura

- `app.py` — rotas e interface Flask
- `urna.py` — registra o voto e envia para o GitHub
- `criptografia_votos.py` — deriva a chave e cifra o voto
- `desencriptografia_votos.py` — lê e conta os votos decifrados
- `autocompletar.py` / `cores_times.py` — dados auxiliares da interface

## Limitações conhecidas

Além dos templates ausentes e da cifra: `urna.py` envia apenas o voto atual no
`PUT` da API do GitHub, o que **substitui** o arquivo inteiro em vez de acrescentar
uma linha. Na prática o arquivo nunca acumula mais de um voto, e a contagem sempre
retorna 1. O parâmetro `user_ip` é recebido e nunca utilizado.
