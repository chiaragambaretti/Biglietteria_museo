# Biglietteria Museo

Progetto realizzato durante il **Corso Data Management con python**
Sistema semplice di **biglietteria per un museo**, sviluppato in Python. Permette di visualizzare gli eventi attivi, acquistare biglietti, salvare le informazioni in un database SQLite e generare automaticamente un PDF del biglietto.

## Funzionalità principali

- Gestione eventi con date di inizio e fine.
- Visualizzazione degli eventi attivi.
- Selezione dell’evento e della data del biglietto.
- Controllo automatico delle date (non puoi acquistare biglietti per date passate o fuori dall’intervallo dell’evento).
- Inserimento dei biglietti nel database SQLite.
- Generazione di un **PDF del biglietto** con ReportLab.

## Requisiti

- Python 3.8 o superiore
- Librerie Python:
  - `reportlab`
  - `sqlite3`
