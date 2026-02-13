# Helper: connects your document chunks to the AI so it can answer questions.
# You can ignore this file at first — just run app.py.

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser


def build_qa_chain(llm, retriever):
    """Builds a simple Q&A chain: get relevant chunks → ask the LLM → return answer."""
    def format_docs(docs):
        return "\n\n".join(d.page_content for d in docs)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "Answer based only on this context:\n\n{context}"),
        ("human", "{question}"),
    ])
    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return chain


def ask(chain, question):
    """Ask a question and get the answer."""
    return chain.invoke(question)
