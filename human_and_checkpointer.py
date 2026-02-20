"""
angGraph’ı LangGraph yapan, diğer kütüphanelerin en çok zorlandığı konu:
İnsan Müdahalesi

Senaryo: Bir yapay zeka ajanımız var. Ajan bir e-posta taslağı yazıyor. Ama biz, ajan "Gönder" düğmesine (Node) basmadan önce durmasını, bize sormasını ve biz "Tamam" dersek devam etmesini istiyoruz.
1. Kavram: Interrupt (Kesinti)
LangGraph'ta bir grafiği derlerken (compile), ona "Şu düğümden önce dur ve bekle" diyebiliriz. Buna interrupt_before denir.
2. Agent 5 Kod Yapısı (Mantık)

"""
# Grafiği derlerken (compile) bu ayarı yapıyoruz:
graph = builder.compile(
    interrupt_before=["send_email_node"] # Bu düğüme gelince DUR!
)
"""
Süreç şöyle işler:
Grafik çalışır.
send_email_node sırası geldiğinde grafik askıya alınır (Suspend).
Grafik o anki durumunu (State) veritabanına kaydeder.
Sen gelip kontrol edersin.
Sen Devam et dediğinde, grafik kaldığı yerden, sanki hiç durmamış gibi devam eder.
Checkpointers (Durum Kaydediciler)
Grafiğin durup beklemesi ve kaldığı yerden devam etmesi için bir hafızaya (belleğe) ihtiyacı vardır. from langgraph.checkpoint.memory import MemorySaver
"""
memory = MemorySaver()

# Grafiği hafıza ile derliyoruz
graph = builder.compile(
    checkpointer=memory,
    interrupt_before=["send_email_node"]
)
 # Not: Bu hafıza sayesinde ajan sadece durup beklemekle kalmaz, aynı zamanda kullanıcının 1 saat sonra gelip "Nerede kalmıştık?" demesini de yönetebilir.

