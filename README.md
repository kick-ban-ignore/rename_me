# 🎬 Dateien umbenennen, easy peasy lemon squeezy

**tl;dr:**
``` 
pip install streamlit
python -m streamlit run rename_me.py
``` 
🥤 🥤 🥤

Ein minimalistisches, webbasiertes Python-Tool auf Basis von **Streamlit**, um chaotisch benannte Video-Dateien (z. B. aus Aufnahmen oder Downloads) im Handumdrehen in ein sauberes, chronologisches **S01E0X**-Schema für Plex, Jellyfin oder Kodi umzubenennen.

Das Tool erkennt automatisch Standard-Nummerierungen in Klammern wie `xyz.ts`, `xyz (1).ts`, `xyz (2).ts` und sortiert sie intelligent vor dem Umbenennen.


## ✨ Features

- **Live-Vorschau:** Gib den Ordnerpfad und den neuen Namen ein und das Tool dir sofort eine Vorher-Nachher-Tabelle, bevor Änderungen vorgenommen werden.
- **Intelligente Sortierung:** Basisdateien ohne Klammer (`xyz.ts`) werden automatisch als Episode 1 (`S01E01`) gewertet, gefolgt von `(1)` als Episode 2 usw.


## 🛠️ Installation & Setup

### 
1. Repository klonen
``` 
git clone https://github.com/kick-ban-ignore/rename_me.git
``` 

2. Abhängigkeiten installieren
Das Tool benötigt Python (getestet mit Python 3.10+) und Streamlit. Installiere Streamlit einfach über dein Terminal:
```Bash
pip install streamlit
``` 

3. Anwendung starten

Starte die Streamlit-App mit folgendem Befehl in deinem Projektordner:
``` Bash
streamlit run rename_me.py
``` 
Falls streamlit als Befehl nicht direkt in deinem PATH gefunden wird, nutze einfach den direkten Aufruf über Python:
``` Bash
python -m streamlit run rename_me.py
``` 
Es öffnet sich automatisch ein neues Fenster in deinem Standard-Webbrowser (üblicherweise unter http://localhost:8501).

Made in Berlin by Max, ❤️ and ☕and some AI for making text more readable 🤖.
