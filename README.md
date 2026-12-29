# LangchainV2

Shared LangChain helpers for the notebooks in this project.

## Create a chat model

The shared factory loads environment variables from the project-root `.env` file
without overriding variables already set in the environment. It defaults to
OpenAI's `gpt-4o` model:

```python
from langchainv2 import create_chat_model

open_ai_model = create_chat_model()
```

Pass another model or provider when needed:

```python
model = create_chat_model("llama3.2", model_provider="ollama")
```
