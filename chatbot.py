from langchain_classic.chains import ConversationalRetrievalChain
from langchain_classic.memory import ConversationBufferWindowMemory
from prompts.system_prompt import SYSTEM_PROMPT
from langchain_core.prompts import PromptTemplate
from services.vector_store import get_vector_store
from services.llm import get_llm

def create_chatbot():
    vector_store = get_vector_store()

    retriever = vector_store.as_retriever(
        search_kwargs={"k":3}
        )
    
    memory = ConversationBufferWindowMemory(
        return_messages=True,
        memory_key="chat_history",
        # chat_memory=True,
        k=5,
        output_key="answer"
    )

    prompt = PromptTemplate(
        template=SYSTEM_PROMPT,
        input_variables=[
            "context",
            "chat_history",
            "question"
        ]
    )
    chain  = ConversationalRetrievalChain.from_llm(
        llm = get_llm(),
        retriever = retriever,
        memory = memory,
        return_source_documents = True
    )

    return chain