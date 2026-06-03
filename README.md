# 🎬 Rename Files, easy peasy lemon squeezy

**tl;dr:**
``` 
pip install streamlit
python -m streamlit run rename_me.py
``` 
🥤 🥤 🥤

A minimalist, web-based Python tool powered by Streamlit to rename chaotically named video files (e.g., from recordings or downloads) into a clean, chronological S01E0X schema for Plex, Jellyfin, or Kodi in no time.

The tool automatically recognizes standard numbering in parentheses like xyz.ts, xyz (1).ts, xyz (2).ts and intelligently sorts them before renaming.

## ✨ Features

-**Live Preview: Enter the folder path and the new name, and the tool will immediately show you a before-and-after table before any changes are made.

-**Intelligent Sorting: Base files without parentheses (xyz.ts) are automatically treated as Episode 1 (S01E01), followed by (1) as Episode 2, and so on.

## 🛠️ Installation & Setup

### 
1. Clone the repository
``` 
git clone https://github.com/kick-ban-ignore/rename_me.git
``` 

2. Install dependencies
The tool requires Python (tested with Python 3.10+) and Streamlit. Simply install Streamlit via your terminal:
```Bash
pip install streamlit
``` 

3. Launch the application

Launch the Streamlit app with the following command in your project folder:
``` Bash
streamlit run rename_me.py
``` 
If the streamlit command is not found directly in your PATH, just use the direct call via Python:
``` Bash
python -m streamlit run rename_me.py
``` 
A new window will automatically open in your default web browser (usually at http://localhost:8501).

Made in Berlin by Max, ❤️ and ☕and some AI for making text more readable 🤖.
