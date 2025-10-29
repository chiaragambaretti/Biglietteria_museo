import sqlite3
import datetime as dt
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


# Funzioni Date

def aaaammgg2ggmmaaaa(data_str):
    """Converte una data da 'aaaa-mm-gg' a 'gg/mm/aaaa'."""
    try:
        return dt.datetime.strptime(data_str, "%Y-%m-%d").strftime("%d/%m/%Y")
    except:
        return data_str

def ggmmaaaa2aaaammgg(data_str):
    """Converte una data da 'gg/mm/aaaa' a 'aaaa-mm-gg'."""
    try:
        return dt.datetime.strptime(data_str, "%d/%m/%Y").strftime("%Y-%m-%d")
    except:
        return data_str


# Funzione per generare il pdf

def genera_biglietto_pdf(evento, data_evento, prezzo, data_acquisto):
    """Genera un file PDF con i dati del biglietto."""
    nome_file = f"Biglietto_{evento.replace(' ', '_')}_{data_evento}.pdf"
    c = canvas.Canvas(nome_file, pagesize=A4)

    c.setFont("Helvetica-Bold", 22)
    c.drawCentredString(300, 780, "Biglietto Museo")

    c.setFont("Helvetica", 14)
    c.drawString(100, 730, f"Evento: {evento}")
    c.drawString(100, 700, f"Data evento: {aaaammgg2ggmmaaaa(data_evento)}")
    c.drawString(100, 670, f"Prezzo: {prezzo:.2f} €")
    c.drawString(100, 640, f"Data acquisto: {aaaammgg2ggmmaaaa(data_acquisto)}")

    c.line(100, 620, 500, 620)
    c.setFont("Helvetica-Oblique", 10)
    c.drawString(100, 600, "Conserva questo biglietto per l’ingresso al museo.")
    c.drawString(100, 580, "Biglietteria Museo Python — generato automaticamente.")

    c.showPage()
    c.save()

    print(f"\n Biglietto salvato come: {nome_file}")


# Connessione al db

conn = sqlite3.connect('BiglietteriaMuseo.db')
cursor = conn.cursor()

oggi = dt.date.today().isoformat()

# Gestione eventi

cursor.execute("""
    SELECT * FROM Evento
    WHERE Data_fine IS NULL OR Data_fine >= ?
""", (oggi,))
lista_eventi = cursor.fetchall()

if not lista_eventi:
    print("Nessun evento disponibile al momento.")
    conn.close()
    exit()

print("\n=== EVENTI DISPONIBILI ===")
for i, evento in enumerate(lista_eventi, start=1):
    titolo = evento[1]
    prezzo = evento[2]
    data_inizio = aaaammgg2ggmmaaaa(evento[3])
    data_fine = aaaammgg2ggmmaaaa(evento[4]) if evento[4] else "a tempo indeterminato"
    print(f"{i}) {titolo} — {prezzo:.2f} € (dal {data_inizio} al {data_fine})")


# Scelta evento

while True:
    try:
        scelta_evento = int(input("\nPer quale evento vuoi acquistare il biglietto?: "))
        if 1 <= scelta_evento <= len(lista_eventi):
            break
        else:
            print("⚠️ Scegli un numero valido tra quelli elencati.")
    except ValueError:
        print("⚠️ Inserisci un numero intero valido.")

evento_scelto = lista_eventi[scelta_evento - 1]
id_evento = evento_scelto[0]
titolo_evento = evento_scelto[1]
prezzo = evento_scelto[2]
data_inizio = evento_scelto[3]
data_fine = evento_scelto[4]


# Scelta data del biglietto

while True:
    data_input = input("📅 Inserisci la data del biglietto (gg/mm/aaaa): ")
    try:
        data_scelta = ggmmaaaa2aaaammgg(data_input)

        if data_scelta < data_inizio:
            print(f"⚠️ La data deve essere successiva al {aaaammgg2ggmmaaaa(data_inizio)}.")
            continue
        if data_fine and data_scelta > data_fine:
            print(f"⚠️ La data deve essere prima del {aaaammgg2ggmmaaaa(data_fine)}.")
            continue
        if data_scelta < oggi:
            print("⚠️ Non puoi scegliere una data passata.")
            continue
        break
    except ValueError:
        print("Formato non valido. Riprova (es. 25/06/2025).")


# Inserimento del biglietto nel bd

data_acquisto = oggi

cursor.execute("""
    INSERT INTO Biglietto (ID_Evento, Data_evento, Prezzo, Data_acquisto)
    VALUES (?, ?, ?, ?)
""", (id_evento, data_scelta, prezzo, data_acquisto))
conn.commit()

# Riepilogo

print("\n Biglietto acquistato con successo!")
print(f"Evento: {titolo_evento}")
print(f"Data evento: {aaaammgg2ggmmaaaa(data_scelta)}")
print(f"Prezzo: {prezzo:.2f} €")
print(f"Data acquisto: {aaaammgg2ggmmaaaa(data_acquisto)}")

# Generazione PDF
genera_biglietto_pdf(titolo_evento, data_scelta, prezzo, data_acquisto)

conn.close()
print("\nGrazie per aver acquistato con Biglietteria Museo 🏛️")

