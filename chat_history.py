#Annotated bir değişken tipine ekstra özellik eklemek içindir
#örneğin messages: Annotated[list, operator.add] dersen;
#"Bu bir listedir AMA ona bir veri geldiğinde şu kuralı (operator.add) uygula" demiş olursun.
#operator.add: Yeni veri geldiğinde "eskiyle yeniyi topla/birleştir" talimatını verir.
#Annotated: Bu iki bilgiyi paketleyip LangGraph'a sunan kutudur.


from typing import Annotated,TypedDict
import operator
class AgentState(TypedDict):
    # 'messages' anahtarı bir listedir. 
    # Annotated ve operator.add sayesinde bu listeye her return yapıldığında 
    # yeni elemanlar listenin sonuna eklenir (Append edilir).
    messages:Annotated[list,operator.add]

def node_1(state: AgentState):
    return {"messages": ["Düğüm 1: Merhaba, nasılsın?"]}

# 2. Düğüm: Kendi mesajını listenin sonuna ekler
def node_2(state: AgentState):
    return {"messages": ["Düğüm 2: İyiyim, teşekkürler!"]}


builder = StateGraph(AgentState)
builder.add_node("n1", node_1)
builder.add_node("n2", node_2)

builder.add_edge(START, "n1")
builder.add_edge("n1", "n2")
builder.add_edge("n2", END)

graph = builder.compile()  