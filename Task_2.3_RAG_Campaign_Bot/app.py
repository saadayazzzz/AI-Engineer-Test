import os
import streamlit as st
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser


load_dotenv()

st.set_page_config(page_title="RAG Campaign Knowledge Bot", page_icon="🤖")
st.title("🤖 RAG-Based Campaign Knowledge Bot")
st.markdown("Ask me anything about our Agency Case Studies or Brand Guidelines. I strictly reference ONLY the provided documents.")

@st.cache_resource
def init_vectorstore():
    data_dir = "data"
    if not os.path.exists(data_dir) or len(os.listdir(data_dir)) == 0:
        return None
    

    loader = PyPDFDirectoryLoader(data_dir)
    docs = loader.load()
    
    for doc in docs:
        filename = os.path.basename(doc.metadata.get("source", "Unknown"))
        doc.metadata["source_name"] = filename


    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    splits = text_splitter.split_documents(docs)
    

    vectorstore = Chroma.from_documents(documents=splits, embedding=OpenAIEmbeddings())
    return vectorstore

def get_rag_chain(vectorstore):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    
    system_prompt = """You are a strict Campaign Knowledge Bot for an advertising agency.
You must answer the user's question based ONLY on the provided context below. 
Under no circumstances should you generate an answer from outside knowledge.
If the context does not contain the answer, you MUST reply exactly with:
"I cannot answer this question as the information is not present in the provided documents."

If you can answer the question based on the context, you MUST format your response exactly as follows:

**Answer:** [Your detailed answer]
**Source Document:** [The base filename of the source document]
**Relevant Quote:** "[An exact word-for-word quote from the context that proves your answer]"

Use the metadata provided in the context to determine the source document name.

CONTEXT:
{context}

Question: {question}
"""
    prompt = PromptTemplate.from_template(system_prompt)
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    
    def format_docs(docs):
        formatted = []
        for d in docs:
            source = d.metadata.get('source_name', 'Unknown')
            formatted.append(f"--- Document: {source} ---\n{d.page_content}")
        return "\n\n".join(formatted)

    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return rag_chain


if not os.environ.get("OPENAI_API_KEY"):
    st.error("⚠️ OPENAI_API_KEY is missing! Please configure the `.env` file.")
    st.stop()


with st.spinner("Indexing PDF Knowledge Base..."):
    vectorstore = init_vectorstore()

if vectorstore is None:
    st.warning("⚠️ No PDFs found in the `data/` directory. Please run `python create_pdfs.py` to generate the dummy data.")
    st.stop()

rag_chain = get_rag_chain(vectorstore)


if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt_text := st.chat_input("Ask a question about StrideGreen, NexaTech, or the Apex Agency..."):
    st.session_state.messages.append({"role": "user", "content": prompt_text})
    with st.chat_message("user"):
        st.markdown(prompt_text)
        
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = rag_chain.invoke(prompt_text)
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                st.error(f"Error executing RAG chain: {e}")
