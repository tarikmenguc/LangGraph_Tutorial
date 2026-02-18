"""
Şu ana kadar yaptığımız grafikler hep düz bir hat üzerindeydi (A -> B -> C). Ama gerçek hayatta ajanların karar vermesi gerekir.
Örn: "Eğer kullanıcı soru sorduysa cevapla, eğer kullanıcı 'çıkış' dediyse bitir."
Bunu yapmak için LangGraph'ta add_conditional_edges (Koşullu Kenarlar) kullanılır.
1. Kavram: Router (Yönlendirici) Fonksiyonu
Bu özel bir fonksiyondur. İş yapmaz, sadece bir sonraki durağın hangisi olacağına karar verir. Bir metin (string) döndürür ve bu metin bir sonraki düğümün ismidir.
2. Agent 3 Kod Yapısı (Mantık Akışı)
Düşün ki bir "Müşteri Destek" botu yapıyoruz. Kullanıcının mesajına göre onu ya "İnsan Desteğine" ya da "Yapay Zekaya" yönlendireceğiz.
"""


""""
add_conditional_edges fonksiyonu 3 parametre alır:
Kaynak Düğüm: Kararın nereden çıkacağı.
Yönlendirici Fonksiyon: "Nereye gidelim?" diyen beyin.
Harita (Mapping): Fonksiyonun döndürdüğü kelime ile düğüm ismini eşleştiren sözlük.
"""

from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class SupportState(TypedDict):
    query: str
    category: str

# Düğümler
def initial_node(state: SupportState):
    print("--- Sorgu Alındı ---")
    return state

def ai_node(state: SupportState):
    print("--- AI Cevap Veriyor ---")
    return state

def human_node(state: SupportState):
    print("--- İnsana Aktarılıyor ---")
    return state

# Yönlendirici
def decide_next_node(state: SupportState):
    # Eğer mesajda "fatura" geçiyorsa insana, geçmiyorsa AI'ya git
    if "fatura" in state["query"].lower():
        return "human"
    else:
        return "ai"
builder = StateGraph(SupportState)

builder.add_node("start_node", initial_node)
builder.add_node("ai_node", ai_node)
builder.add_node("human_node", human_node)

# KOŞULLU BAĞLANTI (Buraya Dikkat!)
builder.add_conditional_edges(
    "start_node",           # 1. Hangi düğümden sonra karar verilecek?
    decide_next_node,       # 2. Kararı hangi fonksiyon verecek?
    {    # 3. Hangi sonuç hangi düğüme gider?
        "human": "human_node",
        "ai": "ai_node"
    }
)

builder.add_edge("ai_node", END)
builder.add_edge("human_node", END)

graph = builder.compile()


builder