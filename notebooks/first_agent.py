from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from accounting_agent.config import API_KEY, BASE_URL, MODEL


def set_llm():
    llm = ChatOpenAI(
        model=MODEL,
        api_key=API_KEY,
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
