import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv()


def get_llm():
    hf_token = os.getenv("HF_TOKEN")

    if not hf_token:
        raise ValueError("HF_TOKEN not found in .env")

    client = InferenceClient(
        api_key=hf_token,
        provider="auto"
    )

    return client