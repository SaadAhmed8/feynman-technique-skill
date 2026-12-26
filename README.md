# Feynman Technique Agent Skill

A **codebase-aware, script-verified** Agent Skill that turns passive reading and AI-generated code into proven understanding. Instead of letting you nod along to jargon or hand-waving, it grills you using Socratic questioning, audits every explanation with a deterministic Python clarity linter, and produces an auditable **Feynman Proof Card**.

---

## Why This Skill Is Different

1. **Code & Diff Defense Mode** — Point the agent at a file, PR, or `git diff`. It silently reads the code first, selects the **2 trickiest mechanisms**, and grills you on how your own code works—and what breaks if a guard or line is removed.
2. **Deterministic Python Clarity Linter (`clarity_audit.py`)** — Uses only the Python 3 standard library. After every explanation, the agent runs the linter to catch:
   - **Weasel / hand-waving words** (`basically`, `simply`, `just`, `handles`, `manages`, `processes`, `optimizes`, `leverages`, `utilizes`, `seamlessly`, `magic`, `automagically`, `stuff`)
   - **Undefined acronyms** (any `2+` uppercase-letter acronym not defined in parentheses or explicitly allowed via `--allowed-terms`)
   - **Overly long sentences** (average words per sentence + any sentence exceeding 28 words)
3. **FDE Design Thinking Personas** — Loaded on demand from [`references/personas.md`](skills/feynman-technique/references/personas.md):
   - **Non-Technical Client (FDE Boardroom):** Business outcomes, operational risk, zero jargon tolerance.
   - **Skeptical Principal Engineer (PR Defense):** Causal mechanics, concurrency/edge cases, and deletion tests.
   - **Curious 12-Year-Old (First Principles):** Physical verbs (*store, copy, wait, compare, reject*) and everyday analogies.
4. **Feynman Proof Cards** — Once your explanation passes `clarity_audit.py` (`clarity_score >= 80` and zero weasel words) and causality holds, the skill generates a Proof Card from [`assets/proof-card-template.md`](skills/feynman-technique/assets/proof-card-template.md) and offers to save it to `docs/feynman/<slug>.md`.

---

## Example Walkthrough

**User:** *"Grill me on how our JWT auth middleware works in `auth.py`."*

**Agent (Skeptical Principal Engineer):** *(silently reads `auth.py`, picks token signature verification)*
> "Walk me through what physically happens when a request arrives with an `Authorization` header. Skip the labels—what gets read, checked, and rejected?"

**User (Attempt 1 — hand-waving):**
> "Our API basically leverages JWT and RBAC to seamlessly handle auth, and it simply manages all the ORM stuff so the backend processes requests automagically without any manual work even when traffic spikes across multiple regions and databases simultaneously."

**Deterministic Linter Run:**
```bash
python skills/feynman-technique/scripts/clarity_audit.py \
  --text "Our API basically leverages JWT and RBAC to seamlessly handle auth, and it simply manages all the ORM stuff so the backend processes requests automagically without any manual work even when traffic spikes across multiple regions and databases simultaneously." \
  --allowed-terms "API"
```

**Sample `clarity_audit.py` JSON Output:**
```json
{
  "clarity_score": 0,
  "pass": false,
  "weasel_words": [
    "basically",
    "leverages",
    "seamlessly",
    "simply",
    "manages",
    "stuff",
    "processes",
    "automagically"
  ],
  "undefined_acronyms": [
    "JWT",
    "RBAC",
    "ORM"
  ],
  "avg_words_per_sentence": 39.0,
  "long_sentences": [
    {
      "word_count": 39,
      "sentence": "Our API basically leverages JWT and RBAC to seamlessly handle auth, and it simply manages all the ORM stuff so the backend processes requests automagically without any manual work even when traffic spikes across multiple regions and databases simultaneously."
    }
  ],
  "top_fix": "Replace hand-waving words ('basically', 'leverages', 'seamlessly') with concrete physical verbs (e.g., reads, copies, compares, waits, rejects)."
}
```

**Agent:** Cites the exact flagged words (`basically`, `leverages`, `seamlessly`, `manages`, `processes`, `automagically`), undefined acronyms (`JWT`, `RBAC`, `ORM`), and the 39-word sentence, then asks 1–2 pointed questions until the explanation passes with concrete verbs, an analogy + where it breaks, and a failure mode.

---

## Installation

### 1. Skills CLI (Recommended)
```bash
npx skills add SaadAhmed8/feynman-technique-skill
```

### 2. Workspace-Local Install
Copy the skill folder into your repository's `.agents/skills/` directory:
```bash
cp -r skills/feynman-technique .agents/skills/feynman-technique
```

### 3. Global Install (Antigravity / Gemini)
Copy the skill folder into your global skills directory:

- **macOS / Linux:**
  ```bash
  mkdir -p ~/.gemini/config/skills
  cp -r skills/feynman-technique ~/.gemini/config/skills/feynman-technique
  ```
- **Windows (PowerShell):**
  ```powershell
  Copy-Item -Path "skills\feynman-technique" -Destination "$HOME\.gemini\config\skills\feynman-technique" -Recurse -Force
  ```

---

## Repository Structure

```text
feynman-technique-skill/
├── LICENSE
├── README.md
└── skills/
    └── feynman-technique/
        ├── SKILL.md
        ├── assets/
        │   └── proof-card-template.md
        ├── references/
        │   └── personas.md
        └── scripts/
            └── clarity_audit.py
```

---

## License

MIT License — Copyright (c) 2026 M. Saad Ahmed. See [LICENSE](LICENSE).
