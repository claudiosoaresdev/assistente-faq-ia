# Assistente FAQ IA

Assistente de perguntas e respostas sobre documentação real de projetos open source, usando **RAG simples**. Inclui avaliação com conjunto de perguntas e respostas esperadas, taxa de acerto medida e relatório de erros.

## Objetivo

- Receber um repositório (link) via API, indexar sua documentação e responder perguntas sobre ela.
- Receber um dataset de perguntas/respostas esperadas via API e avaliar a qualidade do assistente.
- Entregar: **50 perguntas** com respostas esperadas, **taxa de acerto** e **relatório dos erros**.

## Decisões

### Tomadas

| Tema | Decisão |
|---|---|
| Linguagem | Python **3.13** |
| Gerenciador | **uv** (`.python-version` + `pyproject.toml` + `uv.lock`) |
| LLM | **Google Gemini** via API (free tier / mais barato que OpenAI); modelo definido em `GEMINI_MODEL` |
| Banco de vetores | **numpy** atrás de uma interface `VectorStore` (`add()`, `search()`); migração futura para **pgvector** |
| Repositório | Genérico — a API aceita qualquer repo |
| Dataset de avaliação | Injetado via API, vinculado a um repo e a um `commit_sha` fixo |
| Framework da API | **FastAPI** |
| Arquitetura | **Monolito modular** + **Hexagonal (Ports & Adapters)** |
| Layout | **`src/assistente_faq`** (pacote instalável via `uv_build`) |
| Configuração | **`pydantic-settings`** lendo `.env` (modelo versionado em `.env.example`) |
| Lint e formatação | **ruff** (dependência de dev) |
| Testes | **pytest** (dependência de dev); nomes no padrão `test_should_...` |
| Type checker | **basedpyright** (dependência de dev), modo `standard` |
| Branches | **GitHub Flow**: `main` estável + branch por mudança + PR com merge commit |

### Checklist do projeto

**Ambiente e ferramentas:**

- [x] 1. Instalar e entender o `uv`
- [x] 2. Escolher Python 3.13 (`.python-version`)
- [x] 3. Iniciar o projeto (`uv init`)
- [x] 4. Criar o venv (`uv sync`)
- [x] 5. Gerenciar dependências (`uv add`, `--dev`)
- [x] 6. Configurar o `.gitignore`

**Framework e arquitetura:**

- [x] 7. Escolher e instalar FastAPI
- [x] 8. Definir arquitetura: monolito modular + hexagonal
- [x] 9. Organizar o layout `src/assistente_faq`

**Configuração:**

- [x] 10. Configurar segredos e settings (`pydantic-settings` + `.env`, troca para Gemini)

**Qualidade:**

- [x] 11. Lint e formatação com ruff
- [x] 12. Testes com pytest (`test_should_...`)
- [x] 13. Type checker com basedpyright (modo `standard`)

**Git e colaboração:**

- [x] 14. Estratégia GitHub Flow
- [x] Criar o repositório público no GitHub
- [x] Proteger a `main` (exige PR, vale para admins, sem force push)
- [x] Fechar o PR de documentação do GitHub Flow (#1, mergeado)
- [x] Manter o CHANGELOG a cada commit
- [x] Abrir o PR `feature/ingest` → `main` ao final da Fase 1 ([#2](https://github.com/claudiosoaresdev/assistente-faq-ia/pull/2))

**Reprodução:**

- [x] 15. Documentar como reproduzir o ambiente

**Decisões do projeto:**

- [x] Linguagem, gerenciador, framework, arquitetura e layout
- [x] LLM: Google Gemini (`gemini-3.5-flash-lite`)
- [x] Banco de vetores: numpy atrás de `VectorStore`, pgvector depois
- [x] Repositório alvo genérico
- [x] Dataset de avaliação injetado via API, vinculado a `commit_sha`
- [x] Persistência local: `data/` fora do git, com repos clonados e metadados (1.5)
- [ ] Persistência local: vetores (Fase 2)
- [ ] Persistência local: resultados de avaliação (Fase 3)

**Fase 1: Ingestão:**

- [x] 1.1 App FastAPI + `GET /health`
- [x] 1.2 Clone do repositório (`GitRepoFetcher`, `--depth 1`, `commit_sha`)
- [x] 1.3 Filtro de arquivos de documentação (`find_doc_files`)
- [x] Refatoração: organizar `ingest/` em `models`, `ports`, `adapters/` e regras
- [x] 1.4 Rota `POST /repos` com DTOs e tradução de erros em HTTP 4xx
- [x] 1.5 Persistência mínima dos metadados (`repo_id`, url, sha, path)

**Fase 2: RAG (planejada):**

- [ ] Decidir embeddings (Gemini ou modelo local)
- [ ] Decidir estratégia de chunking
- [ ] Implementar o `VectorStore` com numpy
- [ ] Pipeline: chunk → embedding → armazenamento
- [ ] Escrever o prompt do RAG
- [ ] Rota de pergunta com resposta e fontes

**Fase 3: Avaliação (planejada):**

- [ ] Decidir a métrica de acerto (LLM-juiz, similaridade ou keywords)
- [ ] Escolher o repo de referência em versão fixa
- [ ] Escrever as 50 perguntas com respostas esperadas
- [ ] Rota para injetar o dataset via API
- [ ] Calcular a taxa de acerto
- [ ] Gerar o relatório de erros

**Opcional:**

- [ ] Preencher a `description` no `pyproject.toml`
- [ ] Teste de integração de clone real, marcado como `network`

## Arquitetura (planejada)

```
link do repo → clone → filtra docs (.md/.rst) → chunking → embeddings → VectorStore
pergunta → embedding → busca top-k → prompt com contexto → LLM → resposta + fontes
```

## Rotas (planejadas)

```
POST /repos                     → recebe link, clona e indexa → repo_id
POST /repos/{id}/questions      → recebe dataset (JSON) → dataset_id
POST /repos/{id}/ask            → pergunta avulsa
POST /evals                     → {repo_id, dataset_id} → roda avaliação → eval_id
GET  /evals/{id}                → taxa de acerto + relatório de erros
```

## Formato do dataset

```json
[
  {
    "id": "q01",
    "question": "Como definir um path parameter?",
    "expected_answer": "Usando chaves na rota: /items/{item_id}",
    "source": "docs/tutorial/path-params.md"
  }
]
```

- `source` é opcional, mas permite separar **erro de busca** (não recuperou o arquivo certo) de **erro de geração** (recuperou, mas o LLM errou).
- O dataset guarda o `commit_sha` do repo: se o repo for re-indexado em outro commit, a avaliação avisa.

## Processo de setup

Registro passo a passo de como o projeto foi iniciado e o porquê de cada escolha.

### 1. O que é o uv

[uv](https://docs.astral.sh/uv/) é um gerenciador de projetos Python escrito em Rust (da Astral, mesma empresa do `ruff`). Ele substitui várias ferramentas de uma vez:

| Antes | Com uv |
|---|---|
| `pyenv` (instalar versões do Python) | `uv python install` |
| `python -m venv` (ambiente virtual) | `uv venv` / `uv sync` |
| `pip install` | `uv add` |
| `pip freeze > requirements.txt` | `uv.lock` (gerado automaticamente) |
| `poetry` / `pip-tools` | `pyproject.toml` + `uv.lock` |

Por que uv: muito mais rápido que pip, um único comando para tudo e lockfile reprodutível (todo mundo instala exatamente as mesmas versões).

Instalação (uma vez por máquina):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv --version
```

Versão usada neste projeto: `uv 0.9.28`.

### 2. Escolha da versão do Python

Versões disponíveis na máquina foram listadas com:

```bash
uv python list --only-installed
```

Escolhido **Python 3.13**:

- já é o `python3` padrão da máquina;
- estável e suportado por todas as libs previstas (FastAPI, numpy, google-genai);
- 3.14 é muito recente — risco de alguma dependência ainda não ter suporte.

Se a versão não estiver instalada, o uv baixa sozinho:

```bash
uv python install 3.13
```

### 3. Iniciando o projeto

```bash
uv init --python 3.13
```

Arquivos criados:

| Arquivo | Função |
|---|---|
| `pyproject.toml` | Manifesto do projeto: nome, versão, descrição, `requires-python`, dependências |
| `.python-version` | Fixa a versão do Python usada no desenvolvimento (`3.13`) |
| `.gitignore` | Ignora arquivos gerados (cache, venv, builds) |
| `README.md` | Este documento |
| `main.py` | Exemplo "hello world" (removido no passo 9) |
| `.git/` | Repositório git (criado se a pasta ainda não for um) |

Diferença entre os dois arquivos de versão:

- **`.python-version`** → qual Python **usar** para desenvolver (o uv lê isso ao criar o venv).
- **`requires-python = ">=3.13"`** no `pyproject.toml` → quais versões o projeto **aceita**.

### 4. Ambiente virtual (venv)

O **venv** é uma pasta isolada (`.venv/`) com um Python e as libs **só deste projeto**. Evita conflito com outros projetos e com o Python do sistema.

```bash
uv sync
```

O `uv sync`:

1. cria `.venv/` usando a versão do `.python-version`;
2. instala as dependências do `pyproject.toml`;
3. gera/atualiza o `uv.lock` (versões exatas resolvidas).

Não é preciso "ativar" o venv — use `uv run`:

```bash
uv run python --version       # Python 3.13.x
uv run python -c "import assistente_faq"
```

Se preferir ativar manualmente:

```bash
source .venv/bin/activate     # sai com: deactivate
```

### 5. Gerenciando dependências

```bash
uv add <pacote>               # adiciona dependência de produção
uv add --dev <pacote>         # adiciona dependência de desenvolvimento (ex.: pytest, ruff)
uv remove <pacote>            # remove
```

Cada comando atualiza `pyproject.toml` e `uv.lock` juntos.

### 6. .gitignore

Gerado pelo `uv init`, com as seções `Editor`, `Secrets` e `Dados locais` adicionadas depois:

```gitignore
# Python-generated files
__pycache__/      # bytecode compilado
*.py[oc]
build/            # artefatos de build
dist/
wheels/
*.egg-info

# Virtual environments
.venv             # recriável com `uv sync`

# Editor
.vscode/          # configurações pessoais do editor

# Secrets (manter apenas o modelo versionado)
.env              # valores reais: chaves de API
.env.*            # variações (.env.local, .env.prod...)
!.env.example     # exceção: o modelo vai para o git

# Dados locais (repos clonados, vetores, resultados)
data/
```

A exceção `!` precisa vir **depois** da regra que ela anula. Para conferir qual regra se aplica a um arquivo: `git check-ignore -v <arquivo>`.

O que **vai** para o git e o que **não vai**:

| Vai | Não vai |
|---|---|
| `pyproject.toml` | `.venv/` |
| `uv.lock` | `__pycache__/` |
| `.python-version` | `.env` (segredos) |
| `.gitignore`, `README.md`, código | `data/` (repos clonados, vetores) |
| `.env.example` | |
| | `.vscode/` (config pessoal do editor) |

### 7. Framework da API: FastAPI

Comparação considerada:

| | FastAPI | Flask | Django |
|---|---|---|---|
| Validação | Pydantic (automática) | manual/extensão | DRF serializers |
| Docs da API | Swagger automático (`/docs`) | manual | DRF browsable |
| Async | nativo | limitado | parcial |
| Peso | leve | leve | pesado |

Escolhido **FastAPI**: Pydantic valida o dataset de perguntas sem código manual, async ajuda nas chamadas de I/O (Gemini, clone de repo) e `/docs` serve de interface para testar as rotas.

Instalação (no projeto, não no sistema):

```bash
uv add "fastapi[standard]"
uv run fastapi --version
```

O extra `[standard]` inclui `uvicorn` (servidor ASGI), a CLI `fastapi` (`fastapi dev` / `fastapi run`), `httpx` e outros utilitários.

### 8. Arquitetura: monolito modular + hexagonal

Três níveis de decisão, do mais amplo ao mais concreto:

```
Estilo arquitetural   → forma geral do sistema
Padrão arquitetural   → soluções recorrentes dentro dele
Estrutura de pastas   → como isso aparece no código
```

**Estilos considerados:**

| Estilo | Ideia | Decisão |
|---|---|---|
| Monolito modular | 1 deploy, módulos com fronteiras claras | ✅ escolhido |
| Hexagonal (Ports & Adapters) | núcleo define interfaces; infra implementa | ✅ escolhido (versão leve) |
| Camadas (layered) | apresentação → serviço → dados | ❌ acopla regra de negócio à infra |
| Clean Architecture | hexagonal + mais camadas | ❌ cerimônia demais para o tamanho |
| Microsserviços | vários deploys | ❌ complexidade sem ganho |
| Event-driven | comunicação por eventos/filas | ❌ não necessário agora |

**Por quê:** o projeto já tem pontos de troca previstos — numpy → pgvector, embedding local ↔ API, métricas de avaliação diferentes, possível troca de LLM. No hexagonal, cada ponto vira um **port** (interface) e cada opção um **adapter** (implementação); o núcleo não sabe qual está em uso.

**Conceitos:**

- **Port** → interface que o núcleo precisa (ex.: `VectorStore`, `Embedder`, `LLM`). Em Python, um `typing.Protocol`.
- **Adapter** → implementação concreta de um port (ex.: `NumpyVectorStore`, `GeminiLLM`).
- **Adapter de entrada** → quem chama o núcleo (rotas FastAPI).
- **Adapter de saída** → o que o núcleo chama (Gemini, git, numpy, disco).

**Padrões que acompanham:**

| Padrão | Onde |
|---|---|
| Strategy | trocar `VectorStore`, `Embedder`, métrica de avaliação |
| Adapter | envolver SDK do Gemini, git, numpy |
| Repository | persistir repos, datasets, resultados de eval |
| Pipeline | ingestão: clone → filtro → chunk → embed → store |
| Dependency Injection | `Depends()` do FastAPI entrega a implementação certa |
| DTO | modelos Pydantic de entrada/saída da API, separados dos internos |

**Organização: por módulo (não por camada técnica).** Cada módulo é uma etapa do pipeline e contém seus próprios ports e adapters:

```
src/assistente_faq/
├── api/                  # adapter de entrada (HTTP): routes/, schemas/, dependencies, errors
├── ingest/               # clone, filtro, chunking
│   ├── models.py         # dados (ClonedRepo)
│   ├── ports.py          # contratos (RepoFetcher)
│   ├── doc_filter.py     # regra pura: quais arquivos são documentação
│   └── adapters/         # implementações (git_fetcher.py)
├── rag/
│   ├── ports.py          # Protocols
│   ├── service.py        # núcleo
│   └── adapters/         # implementações
├── eval/                 # runner + métricas (strategies)
├── core/                 # config (settings)
└── main.py               # cria o app FastAPI
```

**Regra de dependência:** sempre aponta para dentro. `adapters` importa `ports`, nunca o contrário. O núcleo (`service.py`) não importa `google.genai`, `numpy` nem `fastapi`.

### 9. Layout `src/` e pacote instalável

**Flat vs `src/`:**

| | `src/` | flat |
|---|---|---|
| Onde fica o código | `src/assistente_faq/` | `assistente_faq/` na raiz |
| Import acidental | evitado — testes usam o pacote instalado | pode importar da raiz sem querer |
| Complexidade | um nível a mais | mais simples |

Escolhido **`src/assistente_faq`**: padrão recomendado pela PyPA e pelo uv; pega erros de import cedo nos testes.

**Problema:** o `uv init` (sem `--package`) cria um projeto tipo *app*, sem `[build-system]`. Sem build backend, o projeto não é instalado no `.venv` e `import assistente_faq` não funciona fora da pasta `src/`.

**Passos:**

```bash
rm main.py                                # remove o exemplo do uv init
mkdir -p src/assistente_faq
touch src/assistente_faq/__init__.py      # marca a pasta como pacote Python
```

No `pyproject.toml`:

```toml
[tool.uv.build-backend]
module-name = "assistente_faq"

[build-system]
requires = ["uv_build>=0.9.28,<0.10.0"]
build-backend = "uv_build"
```

- **`[build-system]`** → diz qual ferramenta empacota o projeto (`uv_build`, o backend do próprio uv). Com ele, o `uv sync` instala o projeto no `.venv` em **modo editável**: mudanças no código valem na hora, sem reinstalar.
- **`module-name`** → necessário porque, por padrão, o `uv_build` procura `src/<nome-do-projeto>` normalizado (`assistente_faq_ia`). O pacote se chama `assistente_faq`.

```bash
uv sync
uv run python -c "import assistente_faq; print(assistente_faq.__file__)"
# → .../src/assistente_faq/__init__.py
```

Alternativa para projetos novos: `uv init --package` já cria o layout `src/` e o `[build-system]`.

As pastas dos módulos (`api/`, `ingest/`, `rag/`, `eval/`, `core/`) serão criadas conforme o desenvolvimento.

### 10. Configuração e segredos

**Problema:** chave de API, nome do modelo e caminhos variam por ambiente — e a chave é secreta. Nada disso pode ficar fixo no código, e a chave nunca pode ir para o git (o repo é público).

**Solução em 4 peças:**

| Peça | Papel |
|---|---|
| `.env` | valores reais, local, **ignorado** pelo git |
| `.env.example` | modelo sem valores, **versionado** — documenta as variáveis |
| `pydantic-settings` | lê variáveis de ambiente + `.env`, converte e valida os tipos |
| `.gitignore` | ignora `.env`, `.env.*` e `data/` (ver passo 6) |

**Ordem importa:** atualizar o `.gitignore` **antes** de criar o `.env`, para um `git add .` não subir a chave.

```bash
uv add pydantic-settings       # desde o Pydantic v2, settings é um pacote separado
cp .env.example .env           # depois preencher os valores reais
git status                     # .env NÃO pode aparecer
```

**Variáveis:**

| Variável | Campo | Tipo | Observação |
|---|---|---|---|
| `GEMINI_API_KEY` | `gemini_api_key` | `SecretStr` | mascarada em `print`/logs; valor real só com `.get_secret_value()` |
| `GEMINI_MODEL` | `gemini_model` | `str` | `gemini-3.5-flash-lite` (free tier) |
| `DATA_DIR` | `data_dir` | `Path` | padrão `data` |

O nome da variável vira o campo em snake_case, sem diferenciar maiúsculas/minúsculas. Prioridade: variável de ambiente do processo > `.env` > valor padrão.

**Código:** `src/assistente_faq/core/config.py`

- `Settings(BaseSettings)` com `model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")`.
- `get_settings()` decorada com `@lru_cache`: lê e valida o `.env` uma vez só e devolve sempre a mesma instância. Função (e não variável global) para não criar a configuração no `import` e permitir trocar nos testes (`get_settings.cache_clear()`).
- Os demais módulos não leem variáveis de ambiente diretamente; recebem a configuração de `get_settings()`.

**Decisão sobre valores padrão:** campos sem padrão fazem a app **falhar cedo** (`ValidationError` na inicialização) se a variável faltar. Neste momento os campos `gemini_api_key` e `gemini_model` têm padrão vazio (`""`): a app sobe sem eles e o erro só aparece na primeira chamada ao Gemini.

**Teste:**

```bash
uv run python -c "from assistente_faq.core.config import get_settings; s = get_settings(); print(s.gemini_model, s.gemini_api_key, s.data_dir)"
# → gemini-3.5-flash-lite ********** data
```

#### Troca de LLM: OpenAI → Google Gemini

Decisão revista: Gemini tem **free tier** pela API (entrada e saída gratuitas nos modelos Flash-Lite), enquanto a OpenAI é paga.

| Modelo | Free tier | Pago (entrada / saída por 1M tokens) |
|---|---|---|
| Gemini 3.5 Flash-Lite | ✅ | $0,30 / $2,50 |
| Gemini 3.1 Flash-Lite | ✅ | $0,25 / $1,50 |
| Gemini 2.5 Flash-Lite | ✅ | $0,10 / $0,40 |

Escolhido **`gemini-3.5-flash-lite`** (estável, mais recente com free tier). Chave gerada no [Google AI Studio](https://aistudio.google.com/) → *Get API key*.

Cuidados do free tier:

- **Rate limits** (requisições/minuto, tokens/minuto, requisições/dia) variam por modelo e mudam — conferir em AI Studio → *Rate limits*.
- Avaliação com LLM-juiz faz ~100 chamadas por rodada → pode precisar de pausa/retry.
- No free tier o Google pode usar os dados para melhorar os produtos (ok para documentação pública).
- Só o modo *Standard* tem free tier; cache de contexto e grounding com Google Search não.

Fontes: [preços](https://ai.google.dev/gemini-api/docs/pricing), [rate limits](https://ai.google.dev/gemini-api/docs/rate-limits), [Gemini 3.5 Flash-Lite](https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash-lite).

#### Editor: basedpyright usando o `.venv`

O editor acusava `Não foi possível resolver a importação "pydantic_settings"` mesmo com o pacote instalado: o basedpyright olhava para outro Python. Correção versionada no `pyproject.toml`:

```toml
[tool.basedpyright]
venvPath = "."
venv = ".venv"
```

### 11. Qualidade: ruff (lint + formatação)

**Ferramentas avaliadas:**

| Ferramenta | Papel | Decisão |
|---|---|---|
| ruff | linter + formatador (substitui flake8, isort, black) | ✅ agora |
| pytest | testes | próximo passo |
| basedpyright | type checker (já no editor) | rodar no terminal/CI depois |
| mypy | type checker | ❌ duplicaria o basedpyright |
| pre-commit | roda ruff antes do commit | opcional, depois |

**Instalação como dependência de desenvolvimento:**

```bash
uv add --dev ruff
```

`--dev` coloca o pacote em `[dependency-groups] dev` no `pyproject.toml`: usado para desenvolver, não vai para produção.

**Configuração no `pyproject.toml`:**

```toml
[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP"]
```

| Regra | O que verifica |
|---|---|
| `E` | estilo (pycodestyle) |
| `F` | erros reais (pyflakes): import não usado, variável indefinida |
| `I` | ordem dos imports (isort) |
| `B` | bugs comuns (bugbear): argumento padrão mutável etc. |
| `UP` | moderniza sintaxe para a versão do Python (`Optional[str]` → `str \| None`) |

`line-length = 100` (padrão 88) dá folga para strings e docstrings longas.

**Uso:**

```bash
uv run ruff check            # lista problemas de lint
uv run ruff check --fix      # corrige os automáticos
uv run ruff format --diff    # mostra o que a formatação mudaria
uv run ruff format           # formata
```

Primeira formatação corrigiu o `config.py`: indentação de 2 espaços → 4 (PEP 8), `SettingsConfigDict` em uma linha e 2 linhas em branco entre definições de topo.

### 12. Testes: pytest

**Instalação e configuração:**

```bash
uv add --dev pytest
```

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]       # onde procurar testes (não varre o projeto inteiro)
```

**Estrutura:** `tests/` espelha `src/assistente_faq/`, para achar fácil o teste de cada módulo.

```
tests/
└── core/
    └── test_config.py      # testa src/assistente_faq/core/config.py
```

Sem `__init__.py` nas pastas de teste: o pacote está instalado no `.venv` (passo 9), então `from assistente_faq...` funciona.

O pytest descobre sozinho arquivos `test_*.py` e funções `test_*`.

**Convenção de nomes: `test_should_...`**

A única regra do pytest é o prefixo `test_`. Estilos considerados:

| Estilo | Exemplo |
|---|---|
| comportamento | `test_reads_values_from_environment` |
| **should** (escolhido) | `test_should_read_values_from_environment` |
| unidade_cenário_resultado | `test_settings_missing_variables_uses_defaults` |
| given/when/then | `test_given_no_env_when_loading_then_uses_defaults` |

Regras adotadas:

- verbo no **infinitivo** depois de `should` (`should_read`, não `should_reads`);
- o nome descreve **cenário + resultado esperado** — se falhar, o nome já diz o que quebrou;
- o contexto vem do arquivo (`test_config.py`), não precisa repetir no nome;
- fixtures não são testes: nome normal de função (`isolate_env`).

**Padrão AAA** em cada teste, com uma linha em branco entre os blocos: *Arrange* (preparar), *Act* (executar), *Assert* (verificar).

**Isolamento do ambiente real** — fixture com `autouse=True` (roda antes de todo teste do arquivo):

- `monkeypatch.chdir(tmp_path)` → pasta temporária vazia; o `.env` real não é lido (o `env_file` é relativo à pasta atual).
- `monkeypatch.delenv(..., raising=False)` → remove variáveis do terminal.
- `get_settings.cache_clear()` → evita reaproveitar a instância do teste anterior.
- `monkeypatch` desfaz tudo ao fim de cada teste.

**Testes do `config.py`:**

| Teste | Verifica |
|---|---|
| `test_should_read_values_from_environment` | variáveis de ambiente chegam nos campos (inclui conversão para `Path`) |
| `test_should_use_defaults_when_variables_are_missing` | valores padrão sem variáveis |
| `test_should_mask_api_key` | `SecretStr` mascara em `str` e `repr` |
| `test_should_return_cached_instance` | `get_settings()` devolve o **mesmo objeto** (`is`, não `==`) |

**Rodar:**

```bash
uv run pytest -v
```

Erro comum: `Failed to spawn: pytest` → o pacote não está instalado no `.venv` (faltou o `uv add --dev pytest`).

### 13. Type checker: basedpyright no terminal

O basedpyright já rodava no editor (passo 10). Instalado no projeto, roda também no terminal — checa todos os arquivos de uma vez e pode ir para o CI.

```bash
uv add --dev basedpyright      # traz o Node embutido (nodejs-wheel-binaries); não precisa instalar Node
```

**Modo de rigor** — fixado no `pyproject.toml`, porque o padrão do basedpyright (`recommended`) é bem rígido:

```toml
[tool.basedpyright]
venvPath = "."
venv = ".venv"
typeCheckingMode = "standard"
```

| Modo | O que checa |
|---|---|
| `basic` | só erros óbvios |
| `standard` (escolhido) | equilíbrio; padrão do pyright |
| `strict` | exige tipos em tudo, acusa `Any` implícito |
| `recommended` / `all` | modos extras do basedpyright, mais rígidos |

```bash
uv run basedpyright
# → 0 errors, 0 warnings, 0 notes
```

**Checagens de qualidade do projeto:**

```bash
uv run ruff check        # lint
uv run ruff format       # formatação
uv run basedpyright      # tipos
uv run pytest            # testes
```

### 14. Estratégia de branches: GitHub Flow

Até o passo 13 os commits foram direto na `main`. A partir daqui, toda mudança passa por branch + Pull Request.

**Estratégias consideradas:**

| Estratégia | Como funciona | Decisão |
|---|---|---|
| Trunk-based | commits direto na `main` (ou branches de horas) | ❌ exige CI forte e experiência |
| **GitHub Flow** | `main` sempre estável; branch por mudança → PR → merge | ✅ escolhido |
| Git Flow | `main` + `develop` + `feature/*`, `release/*`, `hotfix/*` | ❌ peso demais para projeto solo; `develop` viraria cópia da `main` |

**Por quê:** cada fase do projeto (ingestão, RAG, avaliação) vira uma branch e um PR — o PR registra a fase com o diff completo e uma descrição, o que ajuda a revisar e aprender.

**Nomes de branch** — mesmos tipos dos commits (Conventional Commits):

| Prefixo | Uso | Exemplo |
|---|---|---|
| `feature/` | funcionalidade nova | `feature/ingest` |
| `fix/` | correção | `fix/chunking-encoding` |
| `docs/` | documentação | `docs/github-flow` |
| `chore/` | configuração, ferramentas | `chore/ci` |
| `refactor/` | refatoração sem mudar comportamento | `refactor/vector-store` |
| `test/` | só testes | `test/eval-metrics` |

**Tipo de merge: merge commit** — preserva os commits passo a passo da branch no histórico da `main` (o *squash* juntaria tudo em um commit só).

**Ciclo:**

```bash
git switch main
git pull                                  # main atualizada
git switch -c feature/<nome>              # nova branch
# ... commits ...
git push -u origin feature/<nome>         # publica a branch
gh pr create --fill                       # abre o PR
gh pr merge --merge --delete-branch       # merge commit + apaga a branch remota
git switch main && git pull               # traz o merge
git branch -d feature/<nome>              # apaga a branch local
```

**Proteção da `main`** (branch protection no GitHub) — ativada:

| Regra | Valor | Efeito |
|---|---|---|
| Exigir Pull Request | sim, **0 aprovações** | push direto na `main` é rejeitado; 0 porque em projeto solo o autor não pode aprovar o próprio PR |
| Incluir administradores (`enforce_admins`) | sim | a regra vale também para o dono do repo |
| Force push | bloqueado | ninguém reescreve o histórico da `main` |
| Apagar a branch | bloqueado | a `main` não pode ser deletada |
| Status checks obrigatórios | nenhum (por enquanto) | quando houver CI, exigir ruff + basedpyright + pytest |

Configurada via API:

```bash
gh api -X PUT repos/claudiosoaresdev/assistente-faq-ia/branches/main/protection --input protection.json
```

```json
{
  "required_status_checks": null,
  "enforce_admins": true,
  "required_pull_request_reviews": { "required_approving_review_count": 0 },
  "restrictions": null,
  "allow_force_pushes": false,
  "allow_deletions": false
}
```

Ou pela interface: *Settings → Branches → Add branch protection rule*.

Consequência: o ajuste de hash no CHANGELOG (que antes era um commit direto na `main`) agora vai junto do PR seguinte.

### 15. Reproduzindo o ambiente (para quem clonar o projeto)

```bash
git clone <url-do-projeto>
cd assistente-faq-ia
uv sync
cp .env.example .env          # preencher GEMINI_API_KEY e GEMINI_MODEL
uv run python --version
uv run pytest                 # testes
uv run ruff check             # lint
uv run basedpyright           # tipos
uv run fastapi dev src/assistente_faq/main.py   # sobe a API em http://127.0.0.1:8000
```

## Desenvolvimento

Registro das fases de código. Cada fase é uma branch (GitHub Flow, passo 14) e um PR.

### Fase 1: Ingestão (`feature/ingest`)

**Status:** concluída. PR [#2](https://github.com/claudiosoaresdev/assistente-faq-ia/pull/2) aberto para `main` (merge commit, passo 14).

**Objetivo:** `POST /repos` recebe o link de um repositório, clona, filtra os arquivos de documentação e devolve um `repo_id`.

Plano:

- [x] 1.1 App FastAPI + `GET /health`
- [x] 1.2 Clone do repositório (`git` via `subprocess`, `--depth 1`, guarda `commit_sha`)
- [x] 1.3 Filtro de arquivos de documentação (`.md`/`.mdx`/`.rst`/`.txt`, ignora pastas de build/deps)
- [x] Refatoração: organizar `ingest/` antes do 1.4 (ver abaixo)
- [x] 1.4 Rota `POST /repos` (DTOs de entrada/saída)
- [x] 1.5 Persistência mínima dos metadados do repo

Chunking e embeddings ficam para a Fase 2 (RAG).

#### Refatoração: organização de `ingest/` (concluída)

**Motivo:** o `ingest/` tinha modelo, contrato, adapter e regra pura no mesmo nível. Separar por papel deixa claro o que é dado, o que é contrato, o que fala com o mundo externo e o que é regra.

**Estrutura alvo:**

```
src/assistente_faq/ingest/
├── __init__.py
├── models.py          # ClonedRepo (dados, sem dependências)
├── ports.py           # RepoFetcher (Protocol)
├── doc_filter.py      # regra pura: quais arquivos são documentação
└── adapters/
    ├── __init__.py
    └── git_fetcher.py # GitRepoFetcher (subprocess)

tests/ingest/
├── test_doc_filter.py
└── adapters/
    └── test_git_fetcher.py
```

**Passos:**

1. Criar `adapters/` e mover `git_fetcher.py` com `git mv`.
2. Mover `ClonedRepo` de `ports.py` para `models.py`.
3. Ajustar o import de `ClonedRepo` em `adapters/git_fetcher.py`.
4. Mover `tests/ingest/test_git_fetcher.py` para `tests/ingest/adapters/`.
5. Trocar o caminho do `monkeypatch` para `assistente_faq.ingest.adapters.git_fetcher.subprocess.run`.
6. Rodar `uv run pytest` (33 testes) e `uv run ruff check`.

**Commit:** separado, como `refactor(ingest): organiza pastas por papel (models, ports, adapters)`.

**Por que o `monkeypatch` importa:** se o caminho da string não bater com o módulo novo, o teste passa a usar o `git` de verdade, sem falhar.

Com o 1.5, entra o adapter de persistência em `adapters/` e um `service.py` no nível de `ingest/`, orquestrando clone, filtro e gravação.

#### 1.1 App FastAPI + `GET /health`

**Estrutura** (hexagonal: `api/` é o adapter de entrada):

```
src/assistente_faq/
├── main.py           # cria o app e registra os routers
└── api/
    ├── __init__.py
    └── health.py     # rota GET /health
```

**`api/health.py`:**

```python
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    status: str


@router.get("/health")
def health() -> HealthResponse:
    return HealthResponse(status="ok")
```

**`main.py`:**

```python
from fastapi import FastAPI

from assistente_faq.api import health

app = FastAPI(title="Assistente FAQ IA", version="0.1.0")

app.include_router(health.router)
```

**Conceitos:**

- **`APIRouter`** → "mini app" com um grupo de rotas; `tags` agrupa no Swagger. Cada grupo (`health`, `repos`, `evals`) fica no seu arquivo em `api/`; o `main.py` só monta as peças com `include_router`.
- **`HealthResponse(BaseModel)`** → DTO de saída: valida, serializa e documenta a resposta.
- **`-> HealthResponse`** → o FastAPI usa a anotação de retorno como `response_model`.
- **`def` vs `async def`** → sem I/O, `def` basta (o FastAPI roda em thread pool, sem bloquear). `async def` quando houver `await`.
- **Import absoluto** (`from assistente_faq.api import health`) → funciona igual no servidor e nos testes, porque o pacote está instalado no `.venv`.

**Rodar:**

```bash
uv run fastapi dev src/assistente_faq/main.py
```

- `fastapi dev` → servidor com **auto-reload** (reinicia ao salvar arquivos).
- O FastAPI achou o app pelo pacote instalado: `Using import string: assistente_faq.main:app`.
- `http://127.0.0.1:8000/health` → `{"status":"ok"}`
- `http://127.0.0.1:8000/docs` → Swagger gerado automaticamente.

**Teste:** `tests/api/routes/test_health.py` com o `TestClient` do FastAPI (usa `httpx`; chama o app direto, sem subir servidor nem abrir porta):

```python
from fastapi.testclient import TestClient

from assistente_faq.main import app

client = TestClient(app)


def test_should_return_ok_status() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
```

```bash
uv run pytest -v     # 5 passed (4 do config + 1 do health)
```

O pytest só coleta arquivos que começam com `test_` — `health_test.py` seria ignorado.

**Formatação ao salvar:** o editor estava usando 2 espaços de indentação e, com o arquivo aberto, regravou a versão antiga por cima do `ruff format`. Solução: extensão Ruff (`charliermarsh.ruff`) com `editor.formatOnSave` no `settings.json` local (`.vscode/` é ignorado pelo git):

```json
"[python]": {
  "editor.defaultFormatter": "charliermarsh.ruff",
  "editor.formatOnSave": true
}
```

#### 1.2 Clone do repositório

**Estrutura** (hexagonal: `models.py` guarda os dados, `ports.py` define o contrato, `adapters/git_fetcher.py` é o adapter de saída):

```
src/assistente_faq/ingest/
├── __init__.py
├── models.py              # ClonedRepo (dados)
├── ports.py               # Protocol RepoFetcher (contrato)
└── adapters/
    ├── __init__.py
    └── git_fetcher.py     # GitRepoFetcher: git via subprocess
tests/ingest/
└── adapters/
    └── test_git_fetcher.py
```

**`ingest/models.py`:**

```python
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ClonedRepo:
    url: str
    commit_sha: str
    path: Path
```

**`ingest/ports.py`:**

```python
from pathlib import Path
from typing import Protocol

from assistente_faq.ingest.models import ClonedRepo


class RepoFetcher(Protocol):
    def fetch(self, url: str, destination: Path) -> ClonedRepo: ...
```

- **`@dataclass(frozen=True)`** → gera `__init__`, `__repr__` e `__eq__`; `frozen` torna imutável. `ClonedRepo` é objeto interno (não vem da rede), então `dataclass` basta — Pydantic fica para os DTOs da API.
- **`Protocol`** → contrato por **tipagem estrutural**: qualquer classe com `fetch` de mesma assinatura satisfaz, sem herdar. O basedpyright confere.
- **`...`** → corpo vazio, padrão em `Protocol`.
- **`destination` como parâmetro** → quem chama decide a pasta; o adapter não conhece `Settings` e fica fácil de testar.

**`ingest/adapters/git_fetcher.py`:**

```python
import os
import subprocess
from pathlib import Path
from urllib.parse import urlparse

from assistente_faq.ingest.models import ClonedRepo

CLONE_TIMEOUT_SECONDS = 120


class GitRepoFetcher:
    def fetch(self, url: str, destination: Path) -> ClonedRepo:
        self._validate_url(url)

        subprocess.run(
            ["git", "clone", "--depth", "1", "--", url, str(destination)],
            check=True,
            capture_output=True,
            text=True,
            timeout=CLONE_TIMEOUT_SECONDS,
            env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
        )

        result = subprocess.run(
            ["git", "-C", str(destination), "rev-parse", "HEAD"],
            check=True,
            capture_output=True,
            text=True,
        )

        return ClonedRepo(url=url, commit_sha=result.stdout.strip(), path=destination)

    @staticmethod
    def _validate_url(url: str) -> None:
        parsed = urlparse(url)
        if parsed.scheme != "https" or not parsed.netloc:
            raise ValueError(f"URL inválida: use https:// ({url!r})")
```

| Detalhe | Por quê |
|---|---|
| `_validate_url` antes de tudo | *fail fast*; só `https://` com domínio — bloqueia `file://`, `ssh://`, `git@...`, caminho local |
| argumentos em **lista** (sem `shell=True`) | URL vira um argumento só; não injeta comandos |
| `"--"` antes da URL | git para de ler opções; URL começando com `-` não vira flag (defesa em camadas) |
| `--depth 1` | só o último commit, sem histórico |
| `check=True` | erro do git vira `CalledProcessError` |
| `capture_output=True, text=True` | saída capturada como `str` |
| `timeout=120` | clone enorme não trava a API (`TimeoutExpired`) |
| `GIT_TERMINAL_PROMPT=0` | repo privado falha na hora em vez de pedir usuário/senha e travar |
| `git -C <pasta> rev-parse HEAD` + `.strip()` | SHA do commit clonado, sem o `\n` |

Para depois: pasta de destino única (pelo `repo_id`, no serviço) e tradução de `CalledProcessError`/`TimeoutExpired` em HTTP 4xx (item 1.4).

**Testes (`tests/ingest/adapters/test_git_fetcher.py`)** — **sem rodar o git de verdade**: `subprocess.run` é trocado por um *fake*, então o teste é rápido, sem rede e determinístico. Verifica o que o código **manda** para o git e o que **faz** com a resposta.

- **`FakeRun`** → classe com `__call__` (a instância se comporta como função); registra as chamadas em `self.calls` e devolve `CompletedProcess`.
- **`monkeypatch.setattr("assistente_faq.ingest.adapters.git_fetcher.subprocess.run", fake)`** → troca o `run` dentro do módulo testado, só durante o teste.
- **`@pytest.mark.parametrize`** → mesmo teste para 6 URLs inválidas (`http://`, `file://`, `git@`, `ssh://`, caminho local, `https://` sem domínio).
- **`pytest.raises(ValueError, match="https")`** → exceção lançada **e** mensagem contém "https".
- **`assert fake_run.calls == []`** → prova que a validação acontece **antes** de qualquer comando.

| Teste | Verifica |
|---|---|
| `test_should_reject_non_https_url` (×6) | URLs inválidas lançam `ValueError` sem chamar o git |
| `test_should_return_cloned_repo_with_commit_sha` | `ClonedRepo` com SHA sem `\n` |
| `test_should_clone_shallow_without_shell` | argumentos exatos do `git clone`, sem shell, com timeout |
| `test_should_disable_git_credential_prompt` | `GIT_TERMINAL_PROMPT=0` no ambiente |
| `test_should_propagate_clone_failure` | erro do git sobe como `CalledProcessError` |

Não coberto: clone real de ponta a ponta (depende de rede) — pode virar um teste marcado `@pytest.mark.network` depois.

```bash
uv run pytest tests/ingest/adapters -v     # 10 passed
```

**Lint `I001`** (bloco de imports): faltava a segunda linha em branco entre os imports e o `@dataclass` — PEP 8 pede 2 antes de definições de topo. Correção automática (`[*]` na mensagem): `uv run ruff check --fix`.

**Nota:** esta seção foi atualizada depois da refatoração que separou `models.py` e `adapters/` (ver "Refatoração" na Fase 1). O código mostrado acima é o estado atual.

#### 1.3 Filtro de arquivos de documentação

**Estrutura:** função pura (sem port: não depende de nada externo, só do filesystem).

```
src/assistente_faq/ingest/
└── doc_filter.py     # find_doc_files(root) -> list[Path]
tests/ingest/
└── test_doc_filter.py
```

**`ingest/doc_filter.py`:**

```python
import os
from pathlib import Path

DOC_EXTENSIONS = frozenset({".md", ".mdx", ".rst", ".txt"})
IGNORED_DIRS = frozenset({".git", "node_modules", ".venv", "venv", "dist", "build", "__pycache__"})
MAX_FILE_BYTES = 1_000_000


def find_doc_files(root: Path) -> list[Path]:
    found: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in IGNORED_DIRS]
        for name in filenames:
            path = Path(dirpath) / name
            if path.suffix.lower() not in DOC_EXTENSIONS:
                continue
            if path.is_symlink() or path.stat().st_size > MAX_FILE_BYTES:
                continue
            found.append(path.relative_to(root))
    return sorted(found)
```

| Detalhe | Por quê |
|---|---|
| `frozenset` | consulta `in` em O(1) e conjunto imutável |
| `os.walk` + `dirnames[:] = ...` | altera a lista **no lugar** → o `os.walk` nem entra nas pastas ignoradas (`dirnames = ...` não teria efeito); mais rápido que `rglob` com `node_modules` |
| `.suffix.lower()` | aceita `README.MD` |
| `is_symlink()` | segurança: repo é de terceiros; symlink pode apontar para fora (ex.: `/etc/passwd`) |
| `MAX_FILE_BYTES` (~1 MB) | pula arquivos gerados/gigantes que só gastariam embedding |
| `relative_to(root)` | caminho relativo para citar a fonte na resposta |
| `sorted(...)` | ordem determinística → testes e avaliação reproduzíveis |

**Testes (`tests/ingest/test_doc_filter.py`)** — usam `tmp_path` para montar um repo falso; helper `write()` cria pastas intermediárias e o arquivo.

| Teste | Verifica |
|---|---|
| `test_should_include_doc_extensions` (×5) | `.md`, `.mdx`, `.rst`, `.txt` e `.MD` maiúsculo entram |
| `test_should_ignore_non_doc_extensions` (×4) | `.py`, `.js`, `.png` e arquivo sem extensão ficam de fora |
| `test_should_skip_ignored_directories` (×5) | `.git`, `node_modules`, `.venv`, `dist`, `build` são podadas |
| `test_should_return_paths_relative_to_root` | caminho relativo à raiz do repo |
| `test_should_return_sorted_paths` | lista ordenada |
| `test_should_skip_files_larger_than_limit` | borda: `MAX_FILE_BYTES + 1` é ignorado |
| `test_should_skip_symlinks` | link para arquivo fora do repo é ignorado |

```bash
uv run pytest -v     # 33 passed (18 do filtro)
```

**Formatação:** o editor salvou com 2 espaços e sem a linha final; `uv run ruff format src tests` corrigiu antes do commit.

#### 1.4 Rota `POST /repos`

**Objetivo:** recebe a URL de um repositório, clona, e devolve o `repo_id` e o `commit_sha`. Ainda não grava nada além da pasta clonada (isso é o 1.5).

**Estrutura:**

```
src/assistente_faq/
├── core/
│   └── config.py          # só settings
├── ingest/
│   ├── models.py          # + IngestedRepo (repo_id, url, commit_sha, path)
│   └── service.py         # RepoIngestService.ingest(url) -> IngestedRepo
├── api/
│   ├── dependencies.py    # get_ingest_service(): monta o service com o GitRepoFetcher
│   ├── errors.py          # traduz erros do domínio em HTTP
│   ├── routes/
│   │   └── repos.py       # APIRouter com POST /repos (201)
│   └── schemas/
│       └── repos.py       # RepoCreate (entrada) e RepoResponse (saída)
└── main.py                # inclui os routers e registra os handlers de erro
tests/api/
└── routes/
    └── test_repos.py
```

| Detalhe | Por quê |
|---|---|
| Rota em `api/routes/repos.py` só chama o service | o router não conhece `subprocess` nem `git` |
| `Depends(get_ingest_service)` (em `api/dependencies.py`) | a dependência é trocada nos testes com `app.dependency_overrides`; o `core` não importa `ingest` |
| `RepoCreate` e `RepoResponse` separados | o que entra e o que sai da API são contratos diferentes |
| `errors.py` separado do `main.py` | o `main` fica só com a montagem do app |
| Erro do git não vai para a resposta | o stderr pode vazar caminhos e detalhes internos |

**Mapeamento de erros:**

| Erro do domínio | HTTP | Resposta |
|---|---|---|
| `ValueError` (URL inválida) | 422 | mensagem da validação |
| `CalledProcessError` (git falhou ao clonar) | 422 | "Não foi possível clonar o repositório." |
| `TimeoutExpired` (clone demorou demais) | 504 | "Tempo esgotado ao clonar o repositório." |

**Testes (`tests/api/routes/test_repos.py`)** — o `GitRepoFetcher` real é usado só no caso de URL inválida, porque a validação acontece antes de qualquer comando. Os outros casos usam um fake que devolve ou lança o erro desejado.

| Teste | Verifica |
|---|---|
| `test_should_return_201_with_repo_data` | status 201, `repo_id`, URL e SHA na resposta |
| `test_should_return_422_for_invalid_url` | `http://` é rejeitado antes do git |
| `test_should_return_422_when_clone_fails` | erro do git vira 422 e o stderr não aparece |
| `test_should_return_504_when_clone_times_out` | timeout vira 504 |

```bash
uv run pytest tests/api -v     # 5 passed (1 do /health + 4 do /repos)
uv run pytest -q               # 50 passed
```

#### 1.5 Persistência mínima dos metadados

**Objetivo:** guardar os metadados de cada repo clonado (`repo_id`, `url`, `commit_sha`, `path`) em disco, sem banco de dados.

**Decisão:** um arquivo JSON por repo, dentro da pasta do próprio clone. Não há arquivo compartilhado, então dois pedidos não disputam a mesma escrita. A pasta `data/` já está no `.gitignore`.

```
data/repos/<repo_id>/
├── (arquivos do clone)
└── metadata.json        # gravado pelo JsonRepoStore
```

**Estrutura:**

```
src/assistente_faq/ingest/
├── ports.py                  # + RepoStore (Protocol): save(repo), get(repo_id)
├── service.py                # ingest() grava o repo depois do clone
└── adapters/
    └── json_store.py         # JsonRepoStore: lê e grava metadata.json
src/assistente_faq/api/
└── dependencies.py           # get_repos_dir() e _build_ingest_service() com o store
tests/ingest/
├── test_service.py           # + test_should_save_repo_metadata_after_clone
└── adapters/
    └── test_json_store.py
```

| Detalhe | Por quê |
|---|---|
| `RepoStore` é um `Protocol` | o service depende do contrato, não do JSON; trocar por SQLite depois não mexe no service |
| `save` cria a pasta se não existir | o clone já cria, mas o store não depende disso |
| `get` valida o `repo_id` com regex (32 hex) | um id como `../etc` não consegue sair da pasta `repos/` |
| `get` devolve `None` quando não acha | quem chama decide o que responder (404 quando existir a rota) |
| `path` salvo como texto | `Path` não vira JSON direto; na leitura volta com `Path(...)` |

**Testes:**

| Teste | Verifica |
|---|---|
| `test_should_save_and_get_repo` | o repo salvo volta igual |
| `test_should_write_metadata_json_in_repo_folder` | o arquivo existe na pasta do repo com o SHA |
| `test_should_return_none_for_unknown_id` | id que não existe devolve `None` |
| `test_should_return_none_for_invalid_id` (×4) | `../etc`, maiúsculas, tamanhos errados ficam de fora |
| `test_should_save_repo_metadata_after_clone` | o service grava o repo após o clone |

```bash
uv run pytest -q               # 50 passed
```

**Ainda não coberto:** rota `GET /repos/{repo_id}` para ler o repo pela API. Fica para decidir.
