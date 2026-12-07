# Changelog

Todas as mudanças notáveis deste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

> **Versão atual:** nenhuma release publicada — manifest em `0.1.0`.
> **Próxima versão prevista:** `0.1.0`, acumulando em `[Unreleased]`.

## [Unreleased]

### Changed
- [`d43a223`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/d43a223a344ee7f1fc16be27a0be8b37346d91b4) — Itens do `CHANGELOG.md` passam a referenciar o hash do commit.
- [`35bfcc0`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/35bfcc0c7b935069ef72977cd6701426e4907d52) — `.gitignore` passa a ignorar `.vscode/` (configurações pessoais do editor).

### Added
- [`c27698c`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/c27698ce40b30fc81bc7ffaa58ece1960ef9a586) — `CHANGELOG.md` seguindo Keep a Changelog 1.1.0 + SemVer 2.0.0.
- [`86e3778`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/86e3778312510a4d523ad6027549fed0c7c29d18) — Layout `src/assistente_faq` com pacote instalável via `uv_build` (`[build-system]` e `module-name` no `pyproject.toml`).
- [`116ec24`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/116ec2438f89704a6e25c6ec44bc819d00058a6e) — Documentação da arquitetura no `README.md`: monolito modular + hexagonal (Ports & Adapters), padrões e regra de dependência.
- [`9a38496`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/9a384968877ce4f41ead5332624a3300e4961ea4) — Dependência `fastapi[standard]` (inclui `uvicorn` e CLI `fastapi`).
- [`33b9d73`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/33b9d73c890534883a5fb11284ec94de6864370f) — `README.md` com proposta do projeto, decisões tomadas/pendentes, rotas e formato do dataset planejados e processo de setup.
- [`74dcbc1`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/74dcbc11f49d331ba53e991622309f82371312f2) — Projeto inicializado com `uv` e Python 3.13 (`pyproject.toml`, `.python-version`, `.gitignore`).

### Removed
- [`86e3778`](https://github.com/claudiosoaresdev/assistente-faq-ia/commit/86e3778312510a4d523ad6027549fed0c7c29d18) — `main.py` de exemplo gerado pelo `uv init`.
