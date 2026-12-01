import os
import sys

from dotenv import load_dotenv

load_dotenv()


def required_env() -> list[str]:
    required = ["OPENAI_API_KEY"]
    if os.getenv("LANGSMITH_TRACING", "").strip().lower() in {"true", "1", "yes"}:
        required.append("LANGSMITH_API_KEY")
    return required


def require_env(names: list[str]) -> None:
    missing = [name for name in names if not os.getenv(name)]
    if missing:
        print(
            "Missing required environment variable(s): " + ", ".join(missing),
            file=sys.stderr,
        )
        print("Copy .env.example to .env and fill in the missing values.", file=sys.stderr)
        raise SystemExit(1)


require_env(required_env())

from langchain.chat_models import init_chat_model


def main() -> None:
    try:
        model = init_chat_model(
            model="stealth/big-pickle",
            model_provider="openai",
            base_url="https://api.xkiro.com/v1",
        )
        response = model.invoke("In one sentence, what is a trace in observability?")
    except Exception as exc:
        print(f"Model call failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(1) from None
    print(response.content)
    print(response.usage_metadata)


if __name__ == "__main__":
    main()
