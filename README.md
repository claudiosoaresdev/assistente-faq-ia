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
| LLM | OpenAI, modelo mais barato (nome exato a confirmar na doc da OpenAI) |
| Banco de vetores | **numpy** atrás de uma interface `VectorStore` (`add()`, `search()`); migração futura para **pgvector** |
| Repositório | Genérico — a API aceita qualquer repo |
| Dataset de avaliação | Injetado via API, vinculado a um repo e a um `commit_sha` fixo |
| Framework da API | **FastAPI** |
| Arquitetura | **Monolito modular** + **Hexagonal (Ports & Adapters)** |
| Layout | **`src/assistente_faq`** (pacote instalável via `uv_build`) |

### Pendentes

**Setup (antes do primeiro código):**

- [x] Framework da API: FastAPI
- [x] Estilo arquitetural: monolito modular + hexagonal
- [x] Layout de pastas: `src/assistente_faq`
- [ ] Configuração e segredos (`.env` + `pydantic-settings`)
- [ ] Estratégia de branches no Git
- [ ] Qualidade: linter/formatter (`ruff`), type checker (`mypy`), testes (`pytest`)
- [ ] Persistência local (`data/` fora do git: repos clonados, vetores, resultados)

**Na fase correspondente:**

- [ ] Embeddings (modelo local vs API)
- [ ] Estratégia de chunking
- [ ] Prompt do RAG
- [ ] Métrica de acerto (LLM-juiz, similaridade semântica ou keywords)
- [ ] Repo de referência para as 50 perguntas (versão fixa)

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
- estável e suportado por todas as libs previstas (FastAPI, numpy, openai);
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

Gerado pelo `uv init` (com a seção `Editor` adicionada depois):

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
.vscode/          # configurações pessoais do editor (adicionado manualmente)
```

O que **vai** para o git e o que **não vai**:

| Vai | Não vai |
|---|---|
| `pyproject.toml` | `.venv/` |
| `uv.lock` | `__pycache__/` |
| `.python-version` | `.env` (segredos) — *a adicionar* |
| `.gitignore`, `README.md`, código | `data/` (repos clonados, vetores) — *a adicionar* |
| | `.vscode/` (config pessoal do editor) |

### 7. Framework da API: FastAPI

Comparação considerada:

| | FastAPI | Flask | Django |
|---|---|---|---|
| Validação | Pydantic (automática) | manual/extensão | DRF serializers |
| Docs da API | Swagger automático (`/docs`) | manual | DRF browsable |
| Async | nativo | limitado | parcial |
| Peso | leve | leve | pesado |

Escolhido **FastAPI**: Pydantic valida o dataset de perguntas sem código manual, async ajuda nas chamadas de I/O (OpenAI, clone de repo) e `/docs` serve de interface para testar as rotas.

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
- **Adapter** → implementação concreta de um port (ex.: `NumpyVectorStore`, `OpenAILLM`).
- **Adapter de entrada** → quem chama o núcleo (rotas FastAPI).
- **Adapter de saída** → o que o núcleo chama (OpenAI, git, numpy, disco).

**Padrões que acompanham:**

| Padrão | Onde |
|---|---|
| Strategy | trocar `VectorStore`, `Embedder`, métrica de avaliação |
| Adapter | envolver SDK OpenAI, git, numpy |
| Repository | persistir repos, datasets, resultados de eval |
| Pipeline | ingestão: clone → filtro → chunk → embed → store |
| Dependency Injection | `Depends()` do FastAPI entrega a implementação certa |
| DTO | modelos Pydantic de entrada/saída da API, separados dos internos |

**Organização: por módulo (não por camada técnica).** Cada módulo é uma etapa do pipeline e contém seus próprios ports e adapters:

```
src/assistente_faq/
├── api/                  # adapter de entrada (HTTP)
├── ingest/               # clone, filtro, chunking
├── rag/
│   ├── ports.py          # Protocols
│   ├── service.py        # núcleo
│   └── adapters/         # implementações
├── eval/                 # runner + métricas (strategies)
├── core/                 # config, wiring de DI, modelos compartilhados
└── main.py               # cria o app FastAPI
```

**Regra de dependência:** sempre aponta para dentro. `adapters` importa `ports`, nunca o contrário. O núcleo (`service.py`) não importa `openai`, `numpy` nem `fastapi`.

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

### 10. Reproduzindo o ambiente (para quem clonar o projeto)

```bash
git clone <url-do-projeto>
cd assistente-faq-ia
uv sync
uv run python --version
```
