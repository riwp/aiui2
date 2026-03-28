# FILE: 01_specs/spec_ui.md
# CM AI Assistant — UI/UX Design System (Ruggedized Cockpit)

## 1. VISUAL IDENTITY
- **Palette:** Primary: `#1A73E8`, Background: `#F0F2F5`, Surface: `#FFFFFF`.
- **Elevation:** Material-style card shadows: `0 1px 3px rgba(0,0,0,0.12)`.

## 2. COMPONENT RULES
- **Sticky Navbar:** 64px height. Navigation links MUST NOT wrap (use `flex-wrap: nowrap` and `overflow-x: auto`).
- **Input Stability:** All form inputs MUST have `font-size: 16px` to prevent mobile OS auto-zoom.
- **Tap Targets:** Buttons and interactive links must be at least 48px in height.
- **Layout:** Max-width 900px centered container.