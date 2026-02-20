"""
şimdi basit node yazmak yerine işin içine beyin ekliyoruz yani llm yerleştireceğim


LLM'ler sadece düz metinle değil, mesaj objeleriyle konuşur:

SystemMessage: Ajana kim olduğunu söyler ("Sen bir matematikçisin").
HumanMessage: Kullanicinin yazdigini soyle.
AIMessage: Yapay zekanin verdigi cevap.


önceki uygulamalarda operator.add kullanmıştım 
ve bu listeleri birleştirmek için kullanılıyordu

ama olayın içinde mesajlar söz konusu ise langgraph
add_messages fonksiyonunu kullanmamıza olanak sağlar 

Bu fonksiyon, eğer aynı ID'ye sahip bir mesaj gelirse onu güncellemeyi,
yeni bir mesaj gelirse eklemeyi bilir.

"""
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages

class AgentState(TypeDict):
    messages:Annotated[list,add_messages]
    #Annotated, bir değişkenin sadece tipini değil, o tiple ilgili ekstra bilgileri (metadata) de taşımasını sağlar. unutma!
"""
add_messages: Listeyi sadece uç uca eklemekle kalmaz, ID kontrolü yaparak mevcut mesajları günceller (upsert).
Fark: operator.add ham birleştirme yaparken, add_messages chat geçmişini akıllıca yönetir.
bu yüzden sohbet geçmişi gibi şeylerde add_messages kullanmak daha mantıklıdır.
"""

from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

llm=ChatOpenAI(model="gpt-4o")

def call_model(state: AgentState):
    response=llm.invoke(state["messages"]) # tüm mesaj geçmişini llm'e gndermek için içeriye state yazdım
    return {"messages": response}  # LLM'in cevabını (AIMessage) listeye eklenmek üzere döndürür
#State içindeki messages listesine git ve bu yeni response objesini ekle
#Buradaki "messages", senin mesajın değil, State içindeki listenin adıdır.
"""
AgentState sınıfı, botunun tüm yaşam döngüsü boyunca neleri "hatırlaması" gerektiğini tanımlayan bir kalıptır.

İşte bu yapının tam olarak ne yaptığı:

1. Hafıza Alanlarını Belirlemek (Content Tanımı)
Dediğin gibi, burada hangi içeriklerin (content) saklanacağını belirliyoruz.

messages: Bu alan sadece metinleri değil, kimin konuştuğunu (User mı, AI mı?),
mesajın ID'sini ve varsa hata mesajlarını saklayan bir listedir
"""
builder = StateGraph(AgentState)
builder.add_node("chatbot",call_model)
builder.add_edge(START,"chatbot")
builder.add_edge("chatbot",END)

graph=builder.compile()
# ama burda bir sorun var sen llmi bağladın ama hafıza koymadın 
"""
Bir önceki yazdığın dosyada yani llm_conn a bakarsan 
ajan konuşur ama bir sonraki soruda ne dediğini unutur. 
öğrendiğin Checkpointer (Memory) yapısını AI ajanına entegre etmem gerekiyor.
Kritik Detay: Hafızayı kullanırken her konuşma için bir thread_id (Konuşma ID'si) belirlemeliyiz. Böylece "Ali ile olan konuşma" ile "Ayşe ile olan konuşma" birbirine karışmaz.
"""

config = {"configurable": {"thread_id": "user_123"}}

# İlk mesaj
graph.invoke({"messages": [HumanMessage(content="Adım Ahmet")]}, config)

# İkinci mesaj (Ajan Ahmet olduğunu hatırlayacak)
graph.invoke({"messages": [HumanMessage(content="Adım neydi?")]}, config)

#unutma!!!
#LangGraph'ta add_messages (veya operator.add) kullandığımızda,
#yeni gelen veri listenin en sonuna eklenir (append). Eski mesajlar silinmez veya yer değiştirmez