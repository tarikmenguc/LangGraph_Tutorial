from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

file_path = "C:/Users/tarik/Desktop/langgraph/example.pdf"

lines = [
    "RAG Test Dokumani",
    "",
    "Bu PDF, Retrieval-Augmented Generation (RAG) denemesi icin hazirlanmistir.",
    "RAG yaklasimi iki adimdan olusur: once dokumandan ilgili bilgi bulunur,",
    "sonra bulunan icerik kullanilarak bir dil modeli cevap uretir.",
    "",
    "LangGraph, ajan akislarini dugumler ve kenarlar ile modellemeye yardimci olur.",
    "Bu projede retrieve dugumu ilgili parcalari bulur, generate dugumu ise yanit uretir.",
    "",
    "Ornek bilgi:",
    "- Python veri bilimi ve yapay zeka projelerinde yaygin kullanilir.",
    "- Vektor veritabani semantik arama icin kullanilir.",
    "- Chunk size 1000, overlap 200 olarak ayarlanmistir.",
]

c = canvas.Canvas(file_path, pagesize=A4)
_, height = A4
text = c.beginText(50, height - 50)
text.setFont("Helvetica", 11)
for line in lines:
    text.textLine(line)
c.drawText(text)
c.save()

print(f"Created: {file_path}")
