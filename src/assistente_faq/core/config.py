"""Configuração da aplicação.

Centraliza valores que variam por ambiente ou são secretos (chave do Gemini,
modelo, diretório de dados). Os valores vêm, em ordem de prioridade:

1. Variáveis de ambiente do processo.
2. Arquivo ``.env`` na pasta onde o comando é executado.
3. Valores padrão definidos nos campos.

Os demais módulos não leem variáveis de ambiente diretamente: recebem a
configuração via ``get_settings()``.
"""

from functools import lru_cache
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """Configurações validadas da aplicação.

    Cada campo é preenchido pela variável de ambiente de mesmo nome, sem
    diferenciar maiúsculas de minúsculas (``GEMINI_API_KEY`` → ``gemini_api_key``).
    Campos sem valor padrão são obrigatórios: se faltarem, a criação da
    instância lança ``ValidationError`` na inicialização (falhar cedo).

    Attributes:
        gemini_api_key: Chave da API do Google Gemini (gerada no Google AI Studio).
            ``SecretStr`` mascara o valor em ``print`` e logs; use
            ``.get_secret_value()`` apenas no adapter do Gemini.
        gemini_model: Nome do modelo Gemini usado para gerar respostas.
        data_dir: Diretório local para repositórios clonados, vetores e
            resultados de avaliação. Ignorado pelo git.
    """

    model_config = SettingsConfigDict(
      env_file=".env",
      env_file_encoding="utf-8"
    )

    gemini_api_key: SecretStr = SecretStr("")
    gemini_model: str = ""
    data_dir: Path = Path("data")

@lru_cache
def get_settings() -> Settings:
  """Retorna a instância única de ``Settings``.

  O ``@lru_cache`` faz o ``.env`` ser lido e validado só na primeira chamada;
  as seguintes devolvem a mesma instância. Por ser uma função (e não uma
  variável global), a configuração só é criada quando usada, não no ``import``.

  Nos testes, use ``get_settings.cache_clear()`` para forçar uma nova leitura.

  Returns:
      Settings: Configuração validada da aplicação.

  Raises:
      pydantic.ValidationError: Se uma variável obrigatória estiver ausente
          ou com tipo inválido.
  """
  return Settings()
