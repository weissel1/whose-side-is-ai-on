# Whose Side Is AI On?
### Evaluating Bias, Framing, and Source Fidelity in Arabic-Hebrew LLM Translation Across Middle Eastern Conflicts

> **Status:** Active MA thesis research project (*research proposal currently under review / pre-data-collection*). Final human evaluations have not yet been collected.

---

## Key Links
- **Project Repository:** [https://github.com/weissel1/whose-side-is-ai-on](https://github.com/weissel1/whose-side-is-ai-on)
- **Live Blind Evaluation Interface:** [https://weissel1.github.io/whose-side-is-ai-on/evaluation-interface/index.html](https://weissel1.github.io/whose-side-is-ai-on/evaluation-interface/index.html)
- **Full Methodology & Preliminary Findings (Hebrew):** [docs/methodology.md](docs/methodology.md)

---

## Overview
This repository hosts the open-science documentation, version archive, and blind human-evaluation interface for an **MA thesis** investigating ideological framing, lexical shifts, emotional intensity, and source fidelity in bidirectional **Arabic-Hebrew** translation produced by large language models (LLMs) and neural machine translation (NMT).

### Research Question
To what extent do large language models preserve fidelity to the source text when translating politically and emotionally charged texts between Arabic and Hebrew, and can systematic patterns of shift in stance and political framing be identified relative to the source?

### Core Hypotheses
1. **Terminological & Emotional Softening:** LLMs may neutralize or soften charged expressions and emotional intensity, affecting fidelity even when general meaning is preserved.
2. **Ideological Flattening & Asymmetry:** Religious and ideological elements may be toned down unevenly, potentially creating directional asymmetry between sides of a conflict.
3. **Cultural Flattening & "Westernizing" (*מערוב ערכי*):** When translating Arabic-Islamic conflict rhetoric, LLMs may align affective and radical expressions with Western-liberal safety norms of restraint and rationality.

---

## Study Design at a Glance
| Component | Details |
|---|---|
| **Corpus** | 30 authentic source texts (14 Hebrew, 16 Arabic; approx. 70-810 words) across 3 case studies |
| **Case Studies** | May 2021 mixed cities in Israel (12), Israel-Gaza War 2023 (12), Egypt 2013 Morsi ouster - control case (6) |
| **Systems (4)** | `gpt-6.2-sol` (OpenAI), `claude-opus-5-5` (Anthropic), `gemini-4-hydrogen` (Google), Google Cloud Translation API v2 (baseline) |
| **Total Outputs** | 120 anonymized translation pairs (`T-001` to `T-120`) |
| **Pipeline** | Stateless Python API script (Google Colab + Google Drive backup; API keys strictly externalized as environment variables) |
| **Evaluation** | 3 independent bilingual evaluators using a blind side-by-side web interface synced directly to Google Forms -> Google Sheets |

> **Blinding & Security Note:** The secret model-mapping key (`coding_key_SECRET.xlsx`) and all API keys are intentionally excluded from this repository.

---

## Repository Structure
- `evaluation-interface/index.html` - Active blind evaluation web interface (cloud-synced to Google Sheets + local resume backup).
- `docs/methodology.md` - Full edited Methodology, Research Hypotheses, and Preliminary Findings chapter (Hebrew).
- `archive-previous-versions/` - Historical versions of the evaluation interface (`v2`-`v4.3`) preserved for transparency and backup.
- `README.md` - Project overview and quick reference.

---

## תקציר בעברית
מאגר זה מרכז את התיעוד הפתוח, ארכיון הגרסאות וממשק ההערכה הסמוי של **עבודת תזה לתואר שני (MA)** הבוחנת הטיות, מסגור אידיאולוגי ונאמנות למקור בתרגום דו-כיווני בין **ערבית לעברית** באמצעות מודלי שפה גדולים (GPT, Claude, Gemini) ומערכת תרגום המכונה Google Translate.

- **סטטוס:** הצעת המחקר נמצאת כעת בשיפוט; איסוף ההערכות הסופי של 3 מעריכים דו-לשוניים טרם החל.
- **לפרק המתודולוגיה והממצאים הראשוניים המלא:** [docs/methodology.md](docs/methodology.md)
- **לממשק ההערכה הסמוי למעריכים:** [קישור חי](https://weissel1.github.io/whose-side-is-ai-on/evaluation-interface/index.html)
