#RAG (Retrieval-Augmented Generation), "Önce oku, sonra cevapla" demektir.
# 3 aşama 

# önce belgeleri bir veritabanına koy

from typing import TypedDict
import os
import sys
# HATALI: from tkinter import END -> DOĞRUSU:
from langgraph.graph import StateGraph, START, END
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.chat_models import ChatOllama

# rag graph yapısı 

class RAGState(TypedDict):
    question: str     
    context: list     
    answer: str        

#Retrieve Node: Soruyu alır, veritabanına gider, ilgili dökümanları bulur ve state'e yazar.
#Generate Node: Soruyu ve bulduğu dökümanları alır, LLM'e "Şu dökümanlara bakarak soruyu çöz" der.  

def build_graph(pdf_path: str = "example.pdf"):
    #pdf yükle
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    # metni parçalara böl ve bunun için ayrı teknikler var
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(docs)

    # vektör veritabanına kaydet
    embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = Chroma.from_documents(documents=splits, embedding=embedding_model)
    retriever = vectorstore.as_retriever()
    llm = ChatOllama(model="llama3.2", temperature=0)

    def retrieve_node(state: RAGState):
        docs = retriever.invoke(state["question"])
        return {"context": docs}

    #cevap üretme nodu
    def generate_node(state: RAGState):
        # Context'i birleştirip dev bir metin yapıyoruz
        content = "\n\n".join([doc.page_content for doc in state["context"]])
        prompt = f"""Aşağıdaki belgelere dayanarak soruyu cevapla:
    BELGELER: {content}
    SORU: {state['question']}"""

        response = llm.invoke(prompt)
        return {"answer": response.content}

    builder = StateGraph(RAGState)
    builder.add_node("retrieve", retrieve_node)
    builder.add_node("generate", generate_node)

    builder.add_edge(START, "retrieve")      # Önce bilgiyi bul
    builder.add_edge("retrieve", "generate") # Sonra cevabı üret
    builder.add_edge("generate", END)         # Bitir

    return builder.compile()


graph = build_graph() if os.path.exists("example.pdf") else None


if __name__ == "__main__":
    if not os.path.exists("example.pdf"):
        print("Hata: example.pdf bulunamadı. Lütfen proje klasörüne example.pdf ekleyin.")
        raise SystemExit(1)

    try:
        if graph is None:
            graph = build_graph("example.pdf")

        question = " ".join(sys.argv[1:]).strip() or "Bu PDF ne anlatıyor?"
        result = graph.invoke({"question": question})
        print("\nSoru:", question)
        print("\nCevap:\n", result.get("answer", "Cevap alınamadı."))
    except Exception as e:
        print("Çalıştırma hatası:", e)
        print("Not: Ollama servisinin açık olduğundan ve llama3.2 modelinin yüklü olduğundan emin olun.")
        raise