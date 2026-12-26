![Feynman Technique Skill](./pic.png)

# Feynman Technique Agent Skill

A **codebase-aware, script-verified** Agent Skill that turns passive reading and AI-generated code into proven understanding. Instead of letting you nod along to jargon or hand-waving, it grills you with Socratic questioning, audits every explanation using a zero-dependency Python clarity linter, and outputs a verifiable **Feynman Proof Card**.

---

## Why This Skill Is Unique

1. **Code-Grounded Defense (`git diff` & Files)** — Point your agent at a file, PR, or `git diff`. It silently inspects the real code first, picks the **2 trickiest mechanisms**, and grills you on how your own code actually works—and what breaks if a guard is removed.
2. **Deterministic Python Clarity Linter (`clarity_audit.py`)** — Zero external dependencies (Python 3 standard library only). Runs after every explanation to flag:
   - **Hand-waving / weasel words** (`basically`, `simply`, `just`, `handles`, `manages`, `processes`, `optimizes`, `leverages`, `utilizes`, `seamlessly`, `magic`, `automagically`, `stuff`)
   - **Undefined acronyms** (any `2+` uppercase-letter acronym not defined in parentheses or explicitly allowed via `--allowed-terms`)
   - **Overly long sentences** (average words per sentence + any sentence exceeding 28 words)
3. **3 FDE Design Thinking Modes & Personas** — Loaded on demand from [`references/personas.md`](skills/feynman-technique/references/personas.md):
   - **Code Defense Mode** → *Skeptical Principal Engineer (PR Defense)*: causal mechanics, edge cases, deletion tests.
   - **FDE Stakeholder Mode** → *Non-Technical Client (FDE Boardroom)*: business outcomes, operational risk, zero jargon tolerance.
   - **Deep Concept Mode** → *Curious 12-Year-Old (First Principles)*: concrete physical verbs (*store, copy, wait, compare, reject*) and everyday analogies.

---

## Quick Add to Any Project

### 1. Skills CLI (Recommended)
```bash
npx skills add SaadAhmed8/feynman-technique-skill
```

### 2. Windows Command Prompt (`cmd`)
```cmd
git clone --depth 1 https://github.com/SaadAhmed8/feynman-technique-skill.git "%TEMP%\feynman-tmp" && xcopy /E /I /Y "%TEMP%\feynman-tmp\skills\feynman-technique" ".agents\skills\feynman-technique" && rmdir /S /Q "%TEMP%\feynman-tmp"
```

### 3. Windows PowerShell
```powershell
git clone --depth 1 https://github.com/SaadAhmed8/feynman-technique-skill.git "$env:TEMP\feynman-tmp"; New-Item -ItemType Directory -Path ".agents\skills" -Force | Out-Null; Copy-Item -Path "$env:TEMP\feynman-tmp\skills\feynman-technique" -Destination ".agents\skills\feynman-technique" -Recurse -Force; Remove-Item -Path "$env:TEMP\feynman-tmp" -Recurse -Force
```

### 4. macOS / Linux (`bash` / `zsh`)
```bash
git clone --depth 1 https://github.com/SaadAhmed8/feynman-technique-skill.git /tmp/feynman-tmp && mkdir -p .agents/skills && cp -r /tmp/feynman-tmp/skills/feynman-technique .agents/skills/feynman-technique && rm -rf /tmp/feynman-tmp
```

### 5. Global Install for Antigravity IDE (`~/.gemini/config/skills/feynman-technique`)

- **macOS / Linux:**
  ```bash
  git clone --depth 1 https://github.com/SaadAhmed8/feynman-technique-skill.git /tmp/feynman-tmp && mkdir -p ~/.gemini/config/skills && cp -r /tmp/feynman-tmp/skills/feynman-technique ~/.gemini/config/skills/feynman-technique && rm -rf /tmp/feynman-tmp
  ```
- **Windows PowerShell:**
  ```powershell
  git clone --depth 1 https://github.com/SaadAhmed8/feynman-technique-skill.git "$env:TEMP\feynman-tmp"; New-Item -ItemType Directory -Path "$HOME\.gemini\config\skills" -Force | Out-Null; Copy-Item -Path "$env:TEMP\feynman-tmp\skills\feynman-technique" -Destination "$HOME\.gemini\config\skills\feynman-technique" -Recurse -Force; Remove-Item -Path "$env:TEMP\feynman-tmp" -Recurse -Force
  ```

---

## Standalone Usage: `clarity_audit.py`

You can run the clarity linter directly from the CLI via `--text` or `stdin`, with optional `--allowed-terms`.

### Example 1: Jargon-Heavy Explanation (FAIL)
```bash
python skills/feynman-technique/scripts/clarity_audit.py \
  --text "Our API basically leverages JWT and RBAC to seamlessly handle auth, and it simply manages all the ORM stuff so the backend processes requests automagically without any manual work even when traffic spikes across multiple regions and databases simultaneously." \
  --allowed-terms "API"
```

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

### Example 2: Plain-English Explanation via `stdin` (PASS)
```bash
echo "When you log in, the server creates a signed pass called a Web Token (WT) and sends it to your browser. On each next request, your browser attaches that pass. The server checks the signature with its secret key and rejects any forged copy." | python skills/feynman-technique/scripts/clarity_audit.py
```

```json
{
  "clarity_score": 100,
  "pass": true,
  "weasel_words": [],
  "undefined_acronyms": [],
  "avg_words_per_sentence": 14.7,
  "long_sentences": [],
  "top_fix": "Clarity audit passed. Explanation is concrete and jargon-free."
}
```

---

## Repository Structure

```text
feynman-technique-skill/
├── LICENSE
├── README.md
├── pic.png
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
