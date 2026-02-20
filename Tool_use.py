# ajanın kendi kendine araçları kullanması gerekiyor 

# mesela hava durumunu sordun ama llm geçmiş bilgilere göre cevap verir 
# ama ona hava durumunu sorgulama aracı eklersen
# düşünür, harekete geçer ve cevaplar 

"""
Düşünür (Reasoning): "Hava durumunu bilmiyorum, o zaman hava durumu aracını kullanmalıyım."
Harekete Geçer (Acting): Aracı çalıştırır ve cevabı alır.
Cevaplar: Aldığı bilgiyi sana söyler.
İşte bu döngüye ReAct (Reasoning + Acting) denir.
"""

# Tool binding (araç bağlama) ile llm'e hangi araçlara sahip olduğunu söylemek lazım.

# basit bir tool tanımlayalım örneğin iki sayıy çarpan bir araç

def multiply(a: int, b: int) -> int:
    return a * b    

tools = [multiply]

llm_with_tools= llm.bind_tools(tools)

"""
React graphının yapısında 2 ana düğüm ve 1 özel yönlendirici vardır 
Düğüm 1 (LLM): Karar verir. "Araca ihtiyacım var mı?"
Düğüm 2 (Tools): Eğer LLM "aracı çalıştır" dediyse, o aracı fiziksel olarak çalıştırır.
Yönlendirici (tools_condition): LLM'in cevabına bakar. 
Eğer LLM "araç kullanacağım" dediyse akışı Tools düğümüne, "cevabım hazır" dediyse END'e yollar.
"""

# langGraph içinde bu yönlendirmeyi otomatik yapan bir fonksiyon var: tools_condition
# bu fonksiyon, LLM'in cevabına bakarak otomatik olarak karar verir

from langgraph.prebuilt import tools_condition

# grapha eklerken:
builder.add_conditional_edges("chatbot", tools_condition)