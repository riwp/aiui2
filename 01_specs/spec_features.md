# CM AI Assistant — Feature Modules

## 1. PROMPT LIBRARY
- **Action:** Full CRUD for `.md` files in `~/aiui2/prompts`.

## 2. BOXING DRILLS TRACKER
- **Storage:** `data/boxing_drills.json`.
- **Fields:** Category, Title, URL, Comments.
- **UI:** JS-based filtering/sorting and inline editing.

## 3. OUTPUT BROWSER
- **Logic:** Scan `saved_outputs/` subfolders: `AI`, `Cooking`, `General`. 
- **Display:** Sort files by timestamp (newest first).

## 4. CODE EVOLUTION (SELF-UPDATE)
- **System Prompt:** Uses `/prompts/Code.md`.
- **Objective:** User describes changes; system re-bundles manifest, rebuilds source, and restarts service.