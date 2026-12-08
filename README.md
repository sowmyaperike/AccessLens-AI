# AccessLens AI
AI-assisted accessibility learning and static HTML auditing for beginner developers.

## Features
- HTML paste, upload, built-in demo
- Heuristic checks for language, title, image alt attributes, accessible names, form labels and heading hierarchy
- Transparent severity-weighted score: 100 minus 10 per high, 5 per medium and 2 per low finding, floored at zero
- Rule-based remediation and downloadable JSON report
- Optional Gemini remediation coach

## Run locally
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
For AI guidance, copy `.env.example` to `.env` and set your own Gemini API key and available model. Never commit `.env`.

## Architecture
```mermaid
graph LR
 A[HTML input] --> B[BeautifulSoup parser]
 B --> C[Rule engine]
 C --> D[Score and findings]
 D --> E[JSON report]
 D --> F[Optional Gemini coach]
```

## Tests
`python -m unittest -v`

## Limitations
This is a prototype, not a WCAG compliance validator. It does not render JavaScript, compute contrast, verify full accessible-name semantics, or test keyboard and screen-reader behavior. Severity and scoring are custom heuristics. Remote URL fetching is deliberately excluded to avoid server-side request forgery risks. Save or copy website HTML to audit it. AI guidance may be incorrect and requires review. No API key is required for the static demo.

## Demo
Select Demo in the app to audit the bundled sample: 63/100, five findings. This is a custom educational score, not a compliance percentage.

## Privacy
HTML is processed locally for rule-based checks. Optional Gemini guidance sends up to 20 finding snippets to the API; use only non-confidential material.

## Roadmap
Rendered-page analysis, contrast checks, keyboard testing and browser integration are future work, not implemented features.
