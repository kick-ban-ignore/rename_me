import os
import re
import streamlit as st

# Dieses Tool benennt Dateien mit dem Muster xyz.ts, xyz (1).ts chronologisch in ein sauberes S01E0X-Schema um.
# Startet via streamlit run rename_me.py bzw. python -m streamlit run rename_me.py  

def extract_number(filename):
    """Extrahiert die Zahl aus Mustern wie 'xyz (1).ts'.

    Basisdateien ohne Zahl (xyz.ts) erhalten die 0, damit sie ganz vorne
    stehen.
    """
    match = re.search(r"\((\d+)\)\.ts$", filename, re.IGNORECASE)
    if match:
        return int(match.group(1))
    return 0


# Seiten-Layout
st.set_page_config(page_title="Dateien umbenennen", page_icon="🎬")

st.title("Dateien umbenennen")
st.markdown(
    "Dieses Tool benennt Dateien mit dem Muster `xyz.ts`, `xyz (1).ts` "
    "chronologisch in ein sauberes Schema wie S01E0X um."
)

st.divider()

# Eingabe
folder_path = st.text_input(
    "1. Pfad zum Ordner eingeben:",
    placeholder="Z.B. C:/Benutzer/Name/Videos/Serie",
)

new_name = st.text_input(
    "2. Neuer Basisname:", value="Neuer Name", placeholder="Z.B. Breaking Bad"
)

if folder_path:
    # Prüfen, ob der Ordner existiert
    if os.path.exists(folder_path):
        # Alle .ts Dateien im Ordner auflisten (Groß-/Kleinschreibung ignorieren)
        files = [
            f
            for f in os.listdir(folder_path)
            if f.lower().endswith(".ts") and not f.startswith(".")
        ]

        if files:
            # Sortierung nach der Nummer in den Klammern
            files.sort(key=extract_number)

            st.subheader("👀 Vorschau der Namensänderung")

            # Erstelle die Liste der Änderungen
            rename_mapping = []
            for idx, old_name in enumerate(files, start=1):
                # Generiert S01E01, S01E02, etc. (mit führender Null bei einstelligen Zahlen)
                new_filename = f"{new_name} S01E{idx:02d}.ts"
                rename_mapping.append((old_name, new_filename))

            # Vorschau als Tabelle anzeigen
            preview_data = [
                {"Alte Datei": old, "Neue Datei": neu}
                for old, neu in rename_mapping
            ]
            st.table(preview_data)

            st.divider()  # Saubere Trennlinie vor dem Button

            # Der Umbenennungs-Button
            if st.button("🚀 Dateien jetzt umbenennen", type="primary"):
                success_count = 0
                error_count = 0

                for old_name, new_filename in rename_mapping:
                    old_full_path = os.path.join(folder_path, old_name)
                    new_full_path = os.path.join(folder_path, new_filename)

                    try:
                        os.rename(old_full_path, new_full_path)
                        success_count += 1
                    except Exception as e:
                        st.error(f"Fehler bei Datei {old_name}: {e}")
                        error_count += 1

                if success_count > 0:
                    st.success(
                        f"Erfolgreich {success_count} Dateien umbenannt!"
                    )

                # Seite neu laden, um die aktualisierte Dateiliste anzuzeigen
                st.rerun()

        else:
            st.warning(
                "Keine Dateien mit der Endung `.ts` in diesem Ordner gefunden."
            )
    else:
        st.error(
            "Der angegebene Pfad existiert nicht. Bitte überprüfe die Schreibweise."
        )

# --- FOOTER ---
st.write("")
st.write("")

st.markdown(
    """
    <style>
    .custom-footer {
        text-align: center;
        margin-top: 50px;
        color: #888888;
        font-size: 14px;
    }
    .custom-footer a {
        color: #ff4b4b; /* Streamlit-Rot für den Link */
        text-decoration: none;
    }
    .custom-footer a:hover {
        text-decoration: underline;
    }
    </style>
    <div class="custom-footer">
        Made in Berlin by <a href="https://github.com/kick-ban-ignore" target="_blank" rel="noopener noreferrer">Max</a>, ❤️ and ☕
    </div>
    """,
    unsafe_allow_html=True,
)