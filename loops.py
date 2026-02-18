"""
bazen bir iş bitene kadar tekrar tekrar yapılması gerekir.
Örnek: Bir yapay zeka bir kod yazıyor. Kodu test ediyor, hata çıkıyor, hatayı düzeltmek için başa dönüyor, tekrar yazıyor ve hata bitene kadar bu döngü devam ediyor.
1. Kavram: Döngü Nasıl Kurulur?
Döngü kurmak için ekstra yeni bir komut yok! Sadece add_conditional_edges fonksiyonunda, bir sonucu kendisinden önceki bir düğüme bağlarsın.

"""
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class LoopState(TypedDict):
    current_value: int
def check_value_node(state: LoopState):
    print(f"Şu anki değer: {state['current_value']}")
    return state
def router_logic(state: LoopState):
    if state["current_value"] < 10:
        return "continue" 
    else:
        return "stop"     
def increase_value_node(state: LoopState):
    print("Değer artırılıyor...")
    return {"current_value": state["current_value"] + 1}

builder = StateGraph(LoopState)

builder.add_node("checker", check_value_node)
builder.add_node("increaser", increase_value_node)

builder.add_edge(START, "checker")

# KRİTİK NOKTA: Koşullu bağlantı ile döngü kuruyoruz
builder.add_conditional_edges(
    "checker",
    router_logic,
    {
        "continue": "increaser", # "continue" dönerse artırıcıya git
        "stop": END              # "stop" dönerse bitir
    }
)

# Artırıcı işini bitirince tekrar kontrolcüye (başa) döner
builder.add_edge("increaser", "checker") 

graph = builder.compile()

# Grafiği en fazla 10 adım (node ziyareti) çalışması için zorla
# Eğer 11. adıma geçerse LangGraph otomatik olarak hata verir ve durur.
graph.invoke(
    {"current_value": 1}, 
    {"recursion_limit": 10} 
)