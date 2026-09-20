from langchain_core.prompts import ChatPromptTemplate


def get_rag_prompt():

    prompt = ChatPromptTemplate.from_template(
        """
        You are a helpful PDF assistant.

        Answer the question using only the provided context.

        If the answer is not available in the context,
        say: "The information is not available in the uploaded PDF."

        Context:
        {context}

        Question:
        {question}

        Answer:
        """
    )

    return prompt