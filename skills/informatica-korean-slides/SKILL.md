---
name: informatica-korean-slides
description: Generate Korean enterprise presentation slides adhering to Informatica's official brand design guidelines and Korean typography rules. Use whenever the user asks to create new slides, build a presentation, or generate a deck in Korean (e.g., "새로운 슬라이드 생성해줘", "슬라이드 만들어줘", "발표자료 작성해줘").
---

# Informatica Korean Slides

Create enterprise-grade 16:9 Korean presentation slides aligned with Informatica's official brand identity and optimized for Korean readability.

## When to Use

- The user asks to create new slides or presentations (e.g., "새로운 슬라이드 생성해줘", "슬라이드 만들어줘", "발표자료 작성해줘").
- The user wants an Informatica-branded deck, customer proposal, executive briefing, or technical architecture presentation in Korean.
- The user wants to convert notes, documents, or outlines into Korean presentation slides.

## Workflow

### 1. Clarify or Infer Inputs
- **Topic & Key Messages**: Core subject and 3–5 main takeaways.
- **Target Audience**: e.g., Enterprise CIOs, data governance leads, or technical architects.
- **Slide Count**: Default to 8–10 slides including cover and closing if unspecified.
- **Output Format**:
  - **Interactive HTML/CSS Deck** (default for live preview/Artifacts/Canvas): Self-contained 16:9 slide deck with keyboard arrow navigation and `Pretendard` webfont CDN.
  - **PowerPoint File / Script** (when `.pptx` download is requested): Generate a `.pptx` file or `python-pptx` script using `Malgun Gothic` and `Arial` for zero font breakage on corporate PCs.
  - **Slide-by-Slide Content Blueprint**: Detailed slide layout, headlines, bullets, and visual notes when the user asks for an outline first.

### 2. Apply Informatica Official Brand Design System
- **Aspect Ratio & Whitespace**: 16:9 widescreen (`1280x720` or `1920x1080`). Keep at least 30% of every slide as open whitespace.
- **Color Palette**:
  - **Primary Accent**: Informatica Orange (`#FF4D00`) — use selectively for key metrics, CTAs, active indicators, and section dividers.
  - **Secondary Accents**: Warm Orange (`#FF7D00`), Deep Orange (`#E23400`), and Brand Blue (`#001AFF`) — use for chart series and diagram differentiation.
  - **Light Slide Backgrounds**: Pure White (`#FFFFFF`) or Soft Gray (`#F7F8FA`).
  - **Dark Slide Backgrounds (Cover / Section Dividers)**: Deep Charcoal (`#1E1E1E`) or Dark Gray (`#373737`).
  - **Typography Colors**: Charcoal (`#373737`) for primary body text; Medium Gray (`#666666`) for secondary text and footers.
- **Visual Motifs**: Clean Enterprise Tech flat design incorporating subtle geometric triangle/diamond accents inspired by the Informatica mark, thin line icons, and subtle card shadows. Avoid cluttered decorations or heavy gradients.

### 3. Enforce Korean Typography & Copywriting Rules
- **Font Pairing**:
  - Korean: `Pretendard` (primary), `Noto Sans KR` (secondary), or `Malgun Gothic` (Office/PPTX compatibility).
  - English & Numbers: `Roboto` or `Inter` (or `Arial` in PPTX).
- **Line Breaking & Alignment**:
  - Always set `word-break: keep-all;` in HTML/CSS so Korean words never split mid-syllable across lines.
  - Use left alignment (`text-align: left`) for all body text, cards, and bullet lists.
- **Spacing & Hierarchy**:
  - **Line Height**: `1.4` to `1.5`.
  - **Letter Spacing**: `-0.02em` to `-0.03em`.
  - **Font Sizes**: Slide Title `24pt–28pt` Bold (max 2 lines), Subheader `16pt–18pt` SemiBold, Body `13pt–15pt` Regular, Captions `10pt–11pt` Regular (`#666666`).
- **Korean B2B Copywriting Style**:
  - Write natural enterprise Korean; avoid literal English translations (e.g., avoid awkward phrases like "데이터의 힘을 잠금 해제하세요").
  - Use concise nominalized bullet endings (`~구축`, `~지원`, `~최적화`, `~강화`) and limit each bullet to a maximum of 2 lines.

### 4. Structure Every Slide for Executive Clarity
- **1 Slide = 1 Message**: Write an Action Title at the top of each slide so the main takeaway is clear from the headline alone.
- **Layout Diversity**: Vary slide layouts across 2-column or 3-column feature cards, comparison tables, step-by-step process flows, and Big Number KPI callouts.
- **Consistent Footer**: Include a thin bottom divider with copyright/confidentiality text on the left (`© Informatica. Confidential.`) and the slide number on the right.