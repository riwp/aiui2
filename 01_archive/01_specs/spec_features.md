# FILE: specs/spec_features.md
# CM AI Assistant — Feature Modules

## 1. MODULE: PROMPT LIBRARY
- **Logic:** CRUD operations for `.md` files in `/prompts`.
- **UI:** Editor card with selector and "New Entry" card.

## 2. MODULE: BOXING DRILLS
- **Storage:** `data/boxing_drills.json`.
- **Logic:** - JS-based sorting (Category/Title).
    - Inline entry row for Category, Title, URL, and Comments.
- **UI:** Material Data Table with horizontal scroll for mobile.

## 3. MODULE: OUTPUT BROWSER
- **Logic:** Recursively scans `/saved_outputs` by category.
- **UI:** Categorized list with "Open" buttons linking to raw files via Flask `send_from_directory`.