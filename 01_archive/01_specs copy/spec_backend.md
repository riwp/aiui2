# FILE: 01_specs/spec_backend.md
# CM AI Assistant — Backend API & Logic Specification

## 1. PERSISTENCE API
- **Boxing:** `GET /load_drills` and `POST /save_drills` (JSON Overwrite).
- **Prompts:** `GET /list_prompts`, `POST /get_prompt_content`, `POST /save_prompt`.

## 2. AI EXECUTION (SDK-SAFE LOGIC)
- **Model:** `gemini-2.5-flash`
- **Initialization Pattern:** 1. Load `GEMINI_API_KEY` from `01_secrets/.env`.
    2. `model = genai.GenerativeModel(model_name="gemini-2.5-flash", system_instruction=prompt_content)`
    3. `response = model.generate_content(user_input, safety_settings=...)`
- **Safety Settings:** Use `BLOCK_NONE` for Harassment, Hate Speech, Sexually Explicit, and Dangerous Content.

## 3. OUTPUT MANAGEMENT
- **Logic:** Recursively scan `saved_outputs/` and serve via `send_from_directory`.