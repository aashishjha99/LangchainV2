from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel

_PROJECT_ROOT = Path(__file__).resolve().parents[2]


def create_chat_model(
    model: str = "gpt-4o",
    *,
    model_provider: str = "openai",
    **kwargs: Any,
) -> BaseChatModel:
    load_dotenv(_PROJECT_ROOT / ".env")
    return init_chat_model(model, model_provider=model_provider, **kwargs)
