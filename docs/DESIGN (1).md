---
name: Modern Academic Intelligence
colors:
  surface: '#f8faf6'
  surface-dim: '#d8dbd7'
  surface-bright: '#f8faf6'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f4f1'
  surface-container: '#eceeeb'
  surface-container-high: '#e7e9e5'
  surface-container-highest: '#e1e3e0'
  on-surface: '#191c1b'
  on-surface-variant: '#404944'
  inverse-surface: '#2e312f'
  inverse-on-surface: '#eff1ee'
  outline: '#707974'
  outline-variant: '#bfc9c3'
  surface-tint: '#2b6954'
  primary: '#003527'
  on-primary: '#ffffff'
  primary-container: '#064e3b'
  on-primary-container: '#80bea6'
  inverse-primary: '#95d3ba'
  secondary: '#695d46'
  on-secondary: '#ffffff'
  secondary-container: '#f1e1c3'
  on-secondary-container: '#6f634b'
  tertiary: '#4f1f19'
  on-tertiary: '#ffffff'
  tertiary-container: '#6b342d'
  on-tertiary-container: '#ea9e93'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#b0f0d6'
  primary-fixed-dim: '#95d3ba'
  on-primary-fixed: '#002117'
  on-primary-fixed-variant: '#0b513d'
  secondary-fixed: '#f1e1c3'
  secondary-fixed-dim: '#d4c5a8'
  on-secondary-fixed: '#231a08'
  on-secondary-fixed-variant: '#504530'
  tertiary-fixed: '#ffdad5'
  tertiary-fixed-dim: '#ffb4a9'
  on-tertiary-fixed: '#380d08'
  on-tertiary-fixed-variant: '#6e372f'
  background: '#f8faf6'
  on-background: '#191c1b'
  surface-variant: '#e1e3e0'
typography:
  display-lg:
    fontFamily: Source Serif 4
    fontSize: 48px
    fontWeight: '700'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Source Serif 4
    fontSize: 32px
    fontWeight: '600'
    lineHeight: '1.2'
  headline-lg-mobile:
    fontFamily: Source Serif 4
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.2'
  body-lg:
    fontFamily: Hanken Grotesk
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Hanken Grotesk
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.5'
  label-sm:
    fontFamily: JetBrains Mono
    fontSize: 12px
    fontWeight: '500'
    lineHeight: '1.0'
    letterSpacing: 0.05em
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  unit: 4px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 40px
  sidebar-left: 280px
  sidebar-right: 360px
---

## Brand & Style
The design system is built for high-stakes academic research and deep learning. It follows a **Modern Academic** aesthetic, blending the prestige of classical scholarship with the precision of cutting-edge AI. The visual narrative centers on "The Digital Library"—a space that feels structured, expansive, and intellectual.

The style leverages **Minimalism** with **Structured Brutalism** elements. It utilizes heavy whitespace, crisp borders, and a rigorous typographic hierarchy to ensure clarity when dealing with dense information. The emotional response should be one of calm focus, authority, and intellectual growth.

## Colors
This design system employs a high-contrast palette designed for long-form reading and intense data analysis. 

- **Primary (Deep Emerald):** Used for primary actions, branding, and representing "Growth/Knowledge."
- **Secondary (Soft Cream):** Used for document canvases, reading backgrounds, and card surfaces to reduce eye strain, mimicking the texture of parchment.
- **Neutral (Dark Navy):** Used for the core UI shell, sidebars, and primary text to establish authority and deep contrast.
- **Semantic Accents:** An energetic emerald (#10B981) is used for "Active" states and "Ready" statuses (e.g., RAG Vector Ready).

## Typography
Typography is the backbone of the academic experience. 
- **Headings:** Use **Source Serif 4** to provide a scholarly, authoritative feel. Large display titles should have tighter letter spacing for a modern editorial look.
- **Interface & Body:** Use **Hanken Grotesk** for its exceptional legibility and clean, contemporary metrics. It handles dense metadata and body copy with ease.
- **Data & System Labels:** Use **JetBrains Mono** for status badges, technical metadata, and AI processing labels to emphasize the platform's computational intelligence.

## Layout & Spacing
The layout follows a **3-Column Dashboard** model designed for maximum utility:
1.  **Navigation (Left):** A slim, high-contrast Dark Navy panel for high-level routing.
2.  **The Vault (Center):** A fluid, expansive area for metrics, document grids, and library views.
3.  **AI Insight Sidebar (Right):** A fixed-width panel for persistent chat and contextual AI intelligence.

Spacing uses a 4px base grid. Content modules are separated by 24px gutters. In document-heavy views, use "Wide Mode" which collapses the sidebars to focus entirely on the reading experience.

## Elevation & Depth
Depth is communicated through **Tonal Layering** and **Crisp Outlines** rather than heavy shadows.
- **Level 0 (Floor):** Dark Navy (#0F172A) for the app shell.
- **Level 1 (Cards):** Soft Cream (#F8E7C9) or slightly lighter Navy surfaces with a 1px solid border.
- **3D Interaction:** Flashcards use a subtle isometric transform and a 4px "hard shadow" (solid color block) to indicate tactile depth.
- **Orbs:** Domain gateways use radial gradients and CSS blurs to create "Glowing Orbs" that appear to sit behind the UI glass, signifying different knowledge domains.

## Shapes
The design system uses a **Soft (0.25rem)** roundedness. This "near-sharp" approach maintains a serious, professional tone while avoiding the aggression of perfectly square corners. 
- **Buttons & Inputs:** Use the standard 4px radius.
- **Domain Cards:** May use `rounded-lg` (8px) to feel more distinct from the core UI.
- **Status Pills:** Fully rounded (pill-shaped) to distinguish them from interactive buttons.

## Components

### 3-Column Dashboard
- **Left Nav:** Transparent backgrounds for items, with an Emerald vertical indicator for active states.
- **Main Vault:** High-contrast cards against the Soft Cream canvas.
- **Right Chat:** A "Monospace" feel for the AI log, using Dark Navy backgrounds and Emerald text.

### Interactive Study Cards
- **3D Flashcards:** Use a "flip" animation on the Y-axis. The front is Soft Cream with Serif typography; the back is Deep Emerald with Cream text.
- **Quiz Cards:** Large, clear borders for options. On selection, use a 2px Emerald border.

### Domain Gateways
- **Glowing Orbs:** Background elements for cards. Each domain (e.g., Medicine, Law, Physics) is assigned a unique gradient glow that pulses slowly.

### Progress & Status
- **RAG Vector Ready:** A pulsing Emerald dot next to a JetBrains Mono label.
- **Extraction Progress:** A thin 4px progress bar with no rounded ends, using a high-contrast Emerald fill against a Navy track.

### Document Tables
- **Library Lists:** Minimalist rows with 1px bottom borders. Hover states should highlight the entire row in a very faint Cream-tinted overlay. Primary column (Title) always uses Source Serif 4.