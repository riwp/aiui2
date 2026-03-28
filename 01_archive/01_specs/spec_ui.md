# FILE: specs/spec_ui.md
# CM AI Assistant — UI/UX Design System

## 1. VISUAL IDENTITY (Google Card / Material)
- **Palette:** - Primary: `#1A73E8` (Blue)
    - Background: `#F0F2F5` (Gray)
    - Surface: `#FFFFFF` (White)
    - Success: `#34A853` (Green)
    - Danger: `#D93025` (Red)
- **Elevation:** `0 1px 3px rgba(0,0,0,0.12)`

## 2. COMPONENT RULES
- **Nav Bar:** - Sticky top, 64px height. High-contrast white text.
    - Layout: Flexbox row with `justify-content: space-between`.
- **Mobile UX & Menu Fix:**
    - **No-Wrap Navigation:** The `.links` container must use `display: flex`, `flex-wrap: nowrap`, and `overflow-x: auto`.
    - **Link Stability:** Use `white-space: nowrap` on all nav links to prevent text splitting.
    - **Header Height:** Ensure the navbar height remains fixed at 64px even on mobile; do not allow vertical expansion.
    - **Tap targets:** Min 48px height for buttons/links.
    - **Typography:** 16px font-size for inputs to prevent iOS/Android "Auto-Zoom".
    - **Layout:** Max-width 900px container.