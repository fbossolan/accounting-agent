import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv(override=True)
BASE_URL = "https://openrouter.ai/api/v1"
MODEL = "openrouter/free"

api_key = os.getenv("OPENROUTER_API_KEY")


def set_llm():
    llm = ChatOpenAI(
        model=MODEL,
        api_key=api_key,
        base_url=BASE_URL,
        max_retries=5,
        timeout=120,
    )
    return llm


def set_prompt_chain(llm):
    base_prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "Você é um contador. Reponda em Português Brasileiro de maneira concisa e sem emojis.",
            ),
            ("human", "Classifique {description}"),
        ]
    )

    chain = base_prompt | llm
    return chain


def invoke_agent():
    description = "papel e toner R$480"
    llm = set_llm()
    chain = set_prompt_chain(llm)
    response = chain.invoke({"description": description})
    return response


if __name__ == "__main__":
    response = invoke_agent()
    used_model = response.response_metadata.get("model_name", "Não especificado")
    print(f"Modelo usado: {used_model}")
    print(response.content)
