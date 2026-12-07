# Changelog

Todas as mudanças notáveis deste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

> **Versão atual:** nenhuma release publicada — manifest em `0.1.0`.
> **Próxima versão prevista:** `0.1.0`, acumulando em `[Unreleased]`.

## [Unreleased]

### Changed
- `.gitignore` passa a ignorar `.vscode/` (configurações pessoais do editor). (35bfcc0)

### Added
- `CHANGELOG.md` seguindo Keep a Changelog 1.1.0 + SemVer 2.0.0. (c27698c)
- Layout `src/assistente_faq` com pacote instalável via `uv_build` (`[build-system]` e `module-name` no `pyproject.toml`). (86e3778)
- Documentação da arquitetura no `README.md`: monolito modular + hexagonal (Ports & Adapters), padrões e regra de dependência. (116ec24)
- Dependência `fastapi[standard]` (inclui `uvicorn` e CLI `fastapi`). (9a38496)
- `README.md` com proposta do projeto, decisões tomadas/pendentes, rotas e formato do dataset planejados e processo de setup. (33b9d73)
- Projeto inicializado com `uv` e Python 3.13 (`pyproject.toml`, `.python-version`, `.gitignore`). (74dcbc1)

### Removed
- `main.py` de exemplo gerado pelo `uv init`. (86e3778)
