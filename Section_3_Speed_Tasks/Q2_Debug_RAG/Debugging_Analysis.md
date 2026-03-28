# Q2: Debugging a Broken LangChain RAG Pipeline

*Since no broken code was explicitly provided in the brief, I have simulated a classic broken LangChain script containing 3 extremely common and fatal bugs, followed by the corrected version and the debugging analysis.*

## The Broken Pipeline (Simulated)
```python
from langchain.document_loaders import TextLoader
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.llms import OpenAI
from langchain.chains import RetrievalQA

def run_broken_rag(file_path, query):
    # BUG 1: Loading a massive document without splitting it
    loader = TextLoader(file_path)
    docs = loader.load()
    
    # BUG 2: Passing raw document strings to Chroma instead of Document objects
    raw_texts = [doc.page_content for doc in docs]
    vectorstore = Chroma.from_texts(raw_texts, OpenAIEmbeddings)
    
    # BUG 3: Using a deprecated/legacy sync LLM wrapper for a modern chat pipeline
    llm = OpenAI(model_name="gpt-4") 
    
    qa_chain = RetrievalQA.from_chain_type(llm, retriever=vectorstore.as_retriever())
    return qa_chain.run(query)
```

---

## 🛠️ The 3 Hidden Bugs Explained

### Bug 1: Context Window Overflow (No Text Splitting)
**The Problem**: The script loads the entire document via `TextLoader` and shoves the whole thing into the vector store as a single chunk. If the document is large (e.g., a 50-page PDF), querying the vector store will pull the entire massive chunk into the LLM prompt, blowing past OpenAI's context token limit (`4097` or `8k` tokens for basic models) and causing a fatal API error.
**The Fix**: Import and apply a `RecursiveCharacterTextSplitter` to chunk the `docs` into manageable ~1000 token slices before vectorizing.

### Bug 2: Loss of Metadata (from_texts vs from_documents)
**The Problem**: By explicitly stripping out `doc.page_content` into a raw string array and using `Chroma.from_texts()`, the pipeline completely destroys the LangChain `Document` metadata (like the source filename or page number). When the QA chain retrieves the answer, it has no idea where it came from, making properly cited RAG impossible.
**The Fix**: Keep the `Document` objects intact by using `Chroma.from_documents(docs, OpenAIEmbeddings())`.

### Bug 3: Using the Legacy `OpenAI` wrapper for a Chat Model (`gpt-4`)
**The Problem**: The script instantiates `OpenAI(model_name="gpt-4")`. The `OpenAI` class in LangChain is hardcoded for legacy generic text-completion endpoints (`/v1/completions`). However, `gpt-4` is a Chat Model requiring the (`/v1/chat/completions`) endpoint. This will throw an immediate runtime endpoint error.
**The Fix**: Use `ChatOpenAI(model_name="gpt-4")` from `langchain_openai`.

---

## The Fixed Pipeline
```python
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA

def run_fixed_rag(file_path, query):
    # Fix 1: Load and explicitly split the document into safe chunks
    loader = TextLoader(file_path)
    raw_docs = loader.load()
    
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    docs = text_splitter.split_documents(raw_docs)
    
    # Fix 2: Use from_documents to preserve LangChain Document Metadata perfectly
    vectorstore = Chroma.from_documents(documents=docs, embedding=OpenAIEmbeddings())
    
    # Fix 3: Correctly instantiate ChatOpenAI for gpt-4 chat models
    llm = ChatOpenAI(model_name="gpt-4", temperature=0) 
    
    qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=vectorstore.as_retriever())
    return qa_chain.invoke({"query": query})
```
