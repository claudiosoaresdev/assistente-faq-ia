# Changelog

Todas as mudanças notáveis deste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

> **Versão atual:** nenhuma release publicada — manifest em `0.1.0`.
> **Próxima versão prevista:** `0.1.0`, acumulando em `[Unreleased]`.

## [Unreleased]

### Changed
- README documenta a Fase 1.3 (filtro de arquivos de documentação e testes).
- [`0162ff9`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/0162ff92b318864380f6328c27dea0d02f657d6b) — README documenta a Fase 1.2 (clone do repositório: port, adapter, segurança e testes).
- [`cfd07de`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/cfd07de0bdef158b864ba0ffb23ab24a9d9caedb) — README documenta o teste do `/health` e a formatação ao salvar no editor.
- [`6acdab3`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/6acdab3069dd784f6f86cb3d9872b0200a2abcad) — README documenta a Fase 1.1 (app FastAPI + `GET /health`) e o comando `fastapi dev`.
- [`a1ab30d`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/a1ab30d14daecc20cbd47942ad6b559c8f1ea181) — Branch `main` protegida no GitHub: exige PR (0 aprovações), vale para admins, bloqueia force push e exclusão.
- [`ef5c88a`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/ef5c88a759588673b165534eb744d39ddb3c728c) — README documenta o passo 14 (estratégia de branches: GitHub Flow, nomes de branch, merge commit).
- [`20e1c43`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/20e1c434e8ef1848fa6e3cd7ef71eb55cfafd087) — README documenta o passo 13 (basedpyright no terminal, modo `standard`).
- [`ebd61c8`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/ebd61c8fe6a7d58feb6a70d79d87274e9d373048) — basedpyright fixado no modo `standard` (`typeCheckingMode`).
- [`a5a71f6`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/a5a71f687de48da378e82740d202b2047a919e31) — README documenta o passo 12 (testes com pytest e convenção `test_should_...`).
- [`6ae2a8e`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/6ae2a8e8ac09156f510b9c3b1783d880afd1bd6c) — README documenta o passo 11 (qualidade: ruff).
- [`77b5661`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/77b5661f877f87ce98e044b6def69401de4990b4) — `config.py` formatado com `ruff format` (indentação de 4 espaços, PEP 8).
- [`5200bd1`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/5200bd109aee1d94246ebf98de25225bd095bac7) — Links pendentes no `CHANGELOG.md` e categorias reordenadas por cronologia.
- [`ddd6ae7`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/ddd6ae7dac49159245436f01c7c9876ec3c7c792) — README documenta o passo 10 (configuração e segredos, troca para Gemini, basedpyright) e o `.gitignore` atualizado.
- [`a948881`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/a948881f37fb836e3d2d88f072ffa6eb91b0a452) — LLM trocado de OpenAI para **Google Gemini** (`gemini-3.5-flash-lite`, free tier): variáveis `GEMINI_API_KEY` e `GEMINI_MODEL`.
- [`18b0a80`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/18b0a80f56085b6f2a28f161a29e0f50120538af) — `[tool.basedpyright]` no `pyproject.toml` aponta para o `.venv` do projeto.
- [`afbb83f`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/afbb83f51eb525be2e1701171854254313d31a8b) — `.gitignore` passa a ignorar `.env`, `.env.*` (exceto `.env.example`) e `data/`.
- [`77ffd57`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/77ffd57d7d4b3ca648762f5c963afe7adb42d4d6) — Itens do `CHANGELOG.md` com link para o commit no GitHub.
- [`d43a223`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/d43a223a344ee7f1fc16be27a0be8b37346d91b4) — Itens do `CHANGELOG.md` passam a referenciar o hash do commit.
- [`35bfcc0`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/35bfcc0c7b935069ef72977cd6701426e4907d52) — `.gitignore` passa a ignorar `.vscode/` (configurações pessoais do editor).

### Added
- [`a1c4254`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/a1c4254a4ea222db84eccb2eadd3924f0efa1de3) — Testes do filtro de documentação: extensões aceitas/ignoradas, pastas podadas, caminho relativo, ordenação, limite de tamanho e symlink.
- [`a51e4c4`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/a51e4c45d933b5570d13f283fea9a1b39d34c0aa) — `find_doc_files` em `ingest/doc_filter.py`: `.md`/`.mdx`/`.rst`/`.txt`, ignora pastas de build/deps, symlinks e arquivos acima de ~1 MB; caminhos relativos e ordenados.
- [`5f2f5f1`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/5f2f5f18e15250b18f3ae631ecf2d04a0b5530d5) — Testes do `GitRepoFetcher` com `subprocess.run` falso: URLs inválidas, argumentos do clone, SHA, prompt de credenciais e falha do git.
- [`ea2f046`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/ea2f0461c8a17ac98409f8de0de34d4cf23a3de8) — `GitRepoFetcher`: clone raso (`--depth 1`) via `subprocess`, só `https://`, timeout de 120s, sem prompt de credenciais; retorna o `commit_sha`.
- [`1317910`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/13179105aeb5f289b24d662bad9f30174b5a9c3b) — Port `RepoFetcher` (`Protocol`) e `ClonedRepo` (`dataclass` imutável) em `ingest/ports.py`.
- [`48e2785`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/48e2785a6638d3f27d080dfa0b4ff81fcc4842c3) — Teste da rota `GET /health` com `TestClient` (`tests/api/test_health.py`).
- [`42d6d6c`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/42d6d6c06b19238ec629860a58c8eeaed23441a5) — App FastAPI (`main.py`) com router `api/health.py` e rota `GET /health` (DTO `HealthResponse`).
- [`f0d3fd6`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/f0d3fd6f1eb825b7bf392c46320bf06f5e27d63b) — `basedpyright` como dependência de desenvolvimento.
- [`38a3cc2`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/38a3cc2c8bd8417f2cb3507407c0aaa8dc13b8e9) — Testes de `core/config.py` em `tests/core/test_config.py` (leitura de variáveis, padrões, mascaramento da chave, cache).
- [`8f4b93e`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/8f4b93e55c74082ce9a69a5aad491ef660bc8f33) — Configuração do pytest no `pyproject.toml` (`testpaths = ["tests"]`).
- [`77e9b0f`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/77e9b0f5d0b4a8c76f88db2763fdc4b1f8f6d334) — `pytest` como dependência de desenvolvimento.
- [`28d6c8f`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/28d6c8fa724c4eabcec0857f5838c7316c397360) — Configuração do ruff no `pyproject.toml`: regras `E`, `F`, `I`, `B`, `UP` e linha de 100.
- [`cfc89ad`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/cfc89ad046ebba7f74c7270de449ef7294d319ba) — `ruff` como dependência de desenvolvimento (`[dependency-groups] dev`).
- [`a948881`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/a948881f37fb836e3d2d88f072ffa6eb91b0a452) — Módulo `core` com `Settings` (`pydantic-settings`) e `get_settings()` com `@lru_cache`; `.env.example` versionado.
- [`4358251`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/435825123a0c4e040323f6850cc1434ee51bdf64) — Dependência `pydantic-settings`.
- [`c27698c`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/c27698ce40b30fc81bc7ffaa58ece1960ef9a586) — `CHANGELOG.md` seguindo Keep a Changelog 1.1.0 + SemVer 2.0.0.
- [`86e3778`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/86e3778312510a4d523ad6027549fed0c7c29d18) — Layout `src/assistente_faq` com pacote instalável via `uv_build` (`[build-system]` e `module-name` no `pyproject.toml`).
- [`116ec24`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/116ec2438f89704a6e25c6ec44bc819d00058a6e) — Documentação da arquitetura no `README.md`: monolito modular + hexagonal (Ports & Adapters), padrões e regra de dependência.
- [`9a38496`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/9a384968877ce4f41ead5332624a3300e4961ea4) — Dependência `fastapi[standard]` (inclui `uvicorn` e CLI `fastapi`).
- [`33b9d73`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/33b9d73c890534883a5fb11284ec94de6864370f) — `README.md` com proposta do projeto, decisões tomadas/pendentes, rotas e formato do dataset planejados e processo de setup.
- [`74dcbc1`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/74dcbc11f49d331ba53e991622309f82371312f2) — Projeto inicializado com `uv` e Python 3.13 (`pyproject.toml`, `.python-version`, `.gitignore`).

### Removed
- [`fe0c361`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/fe0c361484697a41c1ab278f78ab7cdb43dc0337) — Docstrings de `core/config.py` (a explicação do módulo fica no passo 10 do `README.md`).
- [`86e3778`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/86e3778312510a4d523ad6027549fed0c7c29d18) — `main.py` de exemplo gerado pelo `uv init`.
