from langchain.chat_models import initialize_chat_model
import os
from dotenv import load_dotenv
load_dotenv()

api_key = os.environ.get("AZURE_OPENAI_API_KEY")

llm = initialize_chat_model(
    model_name="azure_ai:gpt-4o",
    api_key=api_key,
    api_base=os.environ.get("project_api"),
    api_version="2024-06-01-preview",
    deployment_name="gpt-4o",
    temperature=0.7,
    max_tokens=1000,
    top_p=0.95
)