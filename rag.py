from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

DB_PATH = "vectorstore"

# embeddings must match ingest.py
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# load vector DB
vectordb = Chroma(
    persist_directory=DB_PATH,
    embedding_function=embeddings
)

retriever = vectordb.as_retriever(search_kwargs={"k": 4})

# local LLM via Ollama
llm = Ollama(model="tinyllama")   # ultra-lightweight model (~600MB)

# Custom RAG prompt
template = """Use the following context to answer the question. If you don't know the answer, say "I don't know".

Context:
{context}

Question: {question}

Answer:"""

prompt = PromptTemplate(
    input_variables=["context", "question"],
    template=template
)

# Build RAG chain using LCEL
rag_chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

def ask_question(query):
    # Retrieve relevant documents
    sources = retriever.invoke(query)
    
    # Get answer from the chain
    answer = rag_chain.invoke(query)
    
    return answer, sources