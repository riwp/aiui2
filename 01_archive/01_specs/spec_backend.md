# FILE: specs/spec_backend.md
# CM AI Assistant — Backend API & Logic Specification

## 1. BOXING DRILLS API (Persistence)
- **Endpoint:** `GET /load_drills`
    - Action: Read `data/boxing_drills.json`. Return JSON.
- **Endpoint:** `POST /save_drills`
    - Action: Receive JSON body. Overwrite `data/boxing_drills.json`.

## 2. PROMPT MANAGEMENT API
- **Endpoint:** `GET /list_prompts`
    - Action: List all `.md` files in `/prompts`.
- **Endpoint:** `POST /get_prompt_content`
    - Action: Return raw text of a selected `.md` file.
- **Endpoint:** `POST /save_prompt` / `POST /delete_prompt`
    - Action: Standard CRUD file operations on `/prompts`.

## 3. AI EXECUTION & INGESTION
- **Endpoint:** `POST /stream_insights`
    - Logic: 
        1. Check if input is a URL.
        2. If URL, call `common.scrape_url` (YouTube or Web).
        3. Retrieve selected System Prompt from `/prompts`.
        4. Pass combined context to `gemini_helper.py`.
        5. Return AI response.

## 4. OUTPUT MANAGEMENT
- **Endpoint:** `GET /view_outputs`
    - Logic: Generate directory tree of `/saved_outputs` by category.
- **Endpoint:** `GET /read_output/<category>/<filename>`
    - Logic: Use `send_from_directory` to serve the file.