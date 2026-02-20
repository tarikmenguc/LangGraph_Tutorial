# bu ksımda bir ajanın bağımsız değil denetimli çalışmasını sağlayacağım 

from typing import Annotated, TypedDict
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import HumanMessage

class DrafterState(TypedDict):
    # Tüm konuşma geçmişini ve insan geri bildirimlerini tutar
    messages: Annotated[list, add_messages]

 # iki düğüm tanımlanıyor: biri AI, diğeri ise sadece süreci durdurmak için kullanılan "görünmez" bir insan düğümü.

def assistant_node(state: DrafterState):
    # LLM'i çağırır (Örn: "Bir blog yazısı yaz")
    response = llm.invoke(state["messages"])
    return {"messages": [response]}

# İNSAN ONAYI DÜĞÜMÜ (Aslında iş yapmaz, sadece durak noktasıdır)
def human_node(state: DrafterState):
    return state    

#Burada büyü compile aşamasında gerçekleşiyor.
builder = StateGraph(DrafterState)
builder.add_node("assistant", assistant_node)
builder.add_node("human", human_node)

builder.add_edge(START, "assistant")
builder.add_edge("assistant", "human") # AI yazar, sonra insana gider
builder.add_edge("human", "assistant") # İnsan geri bildirim verirse AI'ya döner

# HAFIZA OLMADAN INTERRUPT ÇALIŞMAZ!
memory = MemorySaver()

# 'human' düğümüne gelmeden HEMEN ÖNCE dur diyoruz
graph = builder.compile(checkpointer=memory, interrupt_before=["human"])
graph.invoke # ile AI'yı başlat. AI yazar ve human düğümüne gelince sistem asılı kalır.
# Sen çıktıyı beğenmezsen şunu yaparsın:
# Geri bildirim ekleme (State güncelleme)
config = {"configurable": {"thread_id": "1"}}
graph.update_state(config, {"messages": [HumanMessage(content="Çok uzun olmuş, kısalt!")]})

# Devam ettirme (None vererek kaldığı yerden devam etmesini sağlarız)
graph.invoke(None, config)