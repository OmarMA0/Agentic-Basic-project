from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model

model = init_chat_model(
    model="stealth/big-pickle",
    model_provider="openai",
    base_url="https://api.xkiro.com/v1",
)
response = model.invoke("In one sentence, what is a trace in observability?")
print(response.content)
print(response.usage_metadata)