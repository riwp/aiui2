"Generate a complete, production-ready 101_repository_source.txt based on the specification.md at the end of this prompt. Use the # FILE: path/to/file.ext header format for every file.

Crucial Rules for Generation:

Zero Truncation: Provide the full, expanded source code for every file. Do not use placeholders like '# ... rest of code here'.

Triple-Quote Protection: To ensure the block remains copy-pasteable and doesn't break the parser, replace all Python triple-quote docstrings (""") with # single-line comments.

Directory Alignment: Ensure common.py explicitly initializes the ~/aiui2 structure and the AI, Cooking, and General subfolders in saved_outputs.

UI Fidelity: Expand all CSS and HTML to match the Google Card/Material Design aesthetic (Background: #F0F2F5, Surface: #FFFFFF, Primary: #1A73E8).

Logic: Ensure app.py includes all Prompt Management routes (CRUD for .md files) and uses port 5020.

Required Output Files:

app.py, common.py, gemini_helper.py, requirements.txt, setup.sh

templates/index.html, templates/manage_prompts.html, static/styles.css

Format: Provide the entire response inside a single code block for easy copying."

---------------------------------------------------------------------------------
specification.md below:

# CM AI Assistant — LLM Code Generation Specification (Revised V6)

## PURPOSE
This document defines a complete specification for generating a production-ready Flask-based AI assistant with a dedicated Prompt Management Library, a Boxing Drills tracker, automated deployment scripts, and a mobile-optimized Google Card-style UI.

## SYSTEM OVERVIEW
A Flask web application with:
- **AI Engine:** Prompt-driven execution via Gemini 2.5 Flash.
- **Ingestion:** Robust content ingestion (YouTube Transcripts + Web Scraping).
- **Prompt Library:** UI to manage system prompts stored as `.md` files.
- **Boxing Drills:** A tabular tracker for boxing techniques, combinations, and video references.
- **Output Browser:** Navigation to view and read saved AI outputs from disk.

**Architecture:** Flask (Backend), Vanilla JS/CSS (Frontend), Filesystem (Storage: .md and .json).

## REQUIRED OUTPUT FILES
1.  **app.py** (Main entry/Routes/CRUD logic/Drills API)
2.  **common.py** (Pathing/Utilities/Scraping/JSON handling)
3.  **gemini_helper.py** (AI Client Logic)
4.  **templates/base.html** (Global Wrapper with Mobile-Optimized Nav Bar)
5.  **templates/index.html** (Main Assistant UI)
6.  **templates/manage_prompts.html** (Prompt Management UI)
7.  **templates/boxing_drills.html** (New: Boxing Drills Tracker UI)
8.  **templates/view_outputs.html** (Browser for Saved Outputs)
9.  **static/styles.css** (Unified Material Card UI + Table Styles)
10. **requirements.txt** (Dependencies)
11. **setup.sh** (Unix deployment automation)

## DIRECTORY STRUCTURE & DATA CATEGORIZATION
/root (typically ~/aiui2)
  app.py
  common.py
  /templates/
  /static/
  /prompts/             # .md system instructions
  /data/                # New: JSON storage for structured data
    boxing_drills.json  # Persistence for the Drills module
  /saved_outputs/       # Organized by category (AI, Cooking, General)
  /TEMP_DIRECTORY/      

## UI SPEC: NAVIGATION & BOXING DRILLS
### PERSISTENT NAV BAR
- **Links:** **Home**, **Prompts**, **Boxing Drills**, **Saved Outputs**.
- **Style:** Fixed/Sticky Top, Primary Blue (#1A73E8), White Text.

### BOXING DRILLS PAGE (`boxing_drills.html`)
- **Layout:** A Material-style data table inside a Card container.
- **Columns:** Category, Title (as clickable URL), Comments, and Action (Delete).
- **Features:** - **Sorting:** Clickable headers (Category, Title) for alphanumeric sorting.
    - **Inline Entry:** An "+ Add" button that reveals an input row for Category, Title, URL, and Comments.
    - **Visuals:** Mobile-responsive table (horizontal scroll on small screens). Use Success Green for "Save" and Danger Red for "Delete".

## BACKEND SPEC: ROUTES & LOGIC
### BOXING DRILLS API
- **GET `/load_drills`:** Return the content of `data/boxing_drills.json`.
- **POST `/save_drills`:** Overwrite `data/boxing_drills.json` with the current table state.

### PROMPT & OUTPUT MANAGEMENT
- **CRUD for Prompts:** API endpoints for listing, reading, saving, and deleting `.md` files in `/prompts`.
- **Output Browser:** Route to browse `/saved_outputs` by category and serve files.

## COMMON MODULE SPEC
### PATH RESOLUTION (STRICT)
- **USER_HOME:** `~/aiui2`.
- **DATA_PATH:** `~/aiui2/data`.
- **PROMPT_PATH:** `~/aiui2/prompts`.
- **OUTPUT_PATH:** `~/aiui2/saved_outputs`.

### SCRAPING & AI
- **Scraping:** User-Agent: Chrome/120. Extract `<p>`, `<h1>-<h6>`, `<li>`.
- **Model:** `gemini-2.5-flash`.

## FLASK CONFIG
- **Initialize:** `app = Flask(__name__, static_folder="static", template_folder="templates")`
- **Start:** `app.run(host="0.0.0.0", port=5020)`