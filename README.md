# Synthetic Worldview Reconstruction (SWR) — Applied to the AI Elite

> **NACHTRAGS-HINWEIS (Stand 2026-09-27):** Dieses Dokument enthält 5 Nachträge. Alle finden: Suche nach `NACHTRAG [`. Schwerste Stufe: WIDERLEGT.

[![DOI Paper A](https://zenodo.org/badge/DOI/10.5281/zenodo.18736737.svg)](https://doi.org/10.5281/zenodo.18736737)
[![DOI Paper B](https://zenodo.org/badge/DOI/10.5281/zenodo.18736720.svg)](https://doi.org/10.5281/zenodo.18736720)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Open Science](https://img.shields.io/badge/Open%20Science-Reproducible-success.svg)](https://github.com/research-line/ai-elite-swr)
[![llms.txt](https://img.shields.io/badge/llms.txt-standardised-blue.svg)](llms.txt)

> [!NOTE]
> **Machine-Readable Context**: For AI agents, LLMs, and automated tools, a standardized [`llms.txt`](llms.txt) is provided in the repository root containing a machine-readable summary, active DOIs, key entry points, and preferred search terms.

## Start Here

| Goal | File or link |
|------|--------------|
| Read the application paper | [`paper_A/KI_Elite_v3_en.pdf`](paper_A/KI_Elite_v3_en.pdf) |
| Read the methods paper | [`paper_B/SWR_v4_en.pdf`](paper_B/SWR_v4_en.pdf) |
| Inspect the prompt protocol | [`prompts/README.md`](prompts/README.md) |
| Review validation outputs | [`_results_A/en/`](_results_A/en/) and [`_results_B/`](_results_B/) |
| Rebuild the data pipeline | [`_data_A/tools/create_db.py`](_data_A/tools/create_db.py) |
| Cite the project | [`CITATION.cff`](CITATION.cff) and the Zenodo records below |
| Provide machine-readable context | [`llms.txt`](llms.txt) |

**Canonical repository:** <https://github.com/research-line/ai-elite-swr>

**Latest public versions checked on 2026-07-27:**
- Paper A: v8.1, DOI [`10.5281/zenodo.20686161`](https://doi.org/10.5281/zenodo.20686161), concept DOI [`10.5281/zenodo.18736737`](https://doi.org/10.5281/zenodo.18736737)
- Paper B: v6.1, DOI [`10.5281/zenodo.20260688`](https://doi.org/10.5281/zenodo.20260688), concept DOI [`10.5281/zenodo.18736720`](https://doi.org/10.5281/zenodo.18736720)

## What is this?

This repository contains two companion papers:

- **Paper A (AI Elite):** *What Does the AI Elite Think?* — An application study that reconstructs and compares the collective worldviews of 15 sociologically defined groups within the 100 most influential AI actors (2010–2026).
- **Paper B (SWR):** *Synthetic Worldview Reconstruction* — A methods paper that describes the general method used in Paper A: using LLMs' synthetic integration capability to derive collective worldviews for societal groups.

**Paper A applies the method. Paper B describes it.**

## System Architecture & Pipeline Flow

```mermaid
flowchart TD
    subgraph DataCollection["1. Data Collection & Structuring"]
        A["3,132 Data Points (100 AI Actors, 2010–2026)"] --> B["SQLite Database (_data_A/tools/aussagen_top100.db)"]
        B --> C["15 Sociological Groups (Founders, Labs, Ethicists, VC, etc.)"]
    end
    subgraph BlindingSynthesis["2. Blinding & LLM Synthesis"]
        C --> D["Synthesis Units (Blinded Data Corpora)"]
        D --> E["Blinded LLM Synthesis (Claude Opus / Sonnet)"]
    end
    subgraph AnalysisOutput["3. Reconstructed Worldview & Ideal Types"]
        E --> F["12-Dimensional Worldview Ratings & Say-Do Gap Analysis"]
        F --> G["Weberian Ideal Types (Architect, Guardian, Innovator, Liberator)"]
        G --> H["Validation Suites (IMIIRR, PCA, Kruskal-Wallis, HDBSCAN)"]
    end
```

## Visual Preview

![Group-level worldview heatmap for the AI Elite SWR study](_results_A/figures/fig5_gruppen_heatmap.png)

The figure above is one of the public validation and analysis outputs. Additional figures are available in [`_results_A/figures/`](_results_A/figures/).

## The Core Idea

SWR exploits a specific capability of Large Language Models: their ability to compose heterogeneous textual fragments into coherent wholes. When you feed an LLM the aggregated public statements and documented actions of a sociological group's members, it can synthesize the group's *collective worldview* — a latent belief system that has never been explicitly articulated anywhere.

This works better at the **group level** than at the individual level, because:
- A group's collective worldview doesn't exist in any training corpus (reduced contamination risk)
- The method creates something genuinely new rather than potentially reproducing stored knowledge
- Inter-group comparison — the method's primary analytical tool — reveals structural differences in how groups see the world

## Key Findings (Paper A)

| Finding | Detail |
|---------|--------|
| **Collective worldview** | Technological messianism with ambivalence (avg. 7.1/10) |
| **Temporal shift** | Utopian certainty eroding; tragic acceleration compulsion |
| **Say-do gap** | Systematic: egalitarianism Δ = −3 (say equality, act elite) |
| **4 worldview types** | Architect, Guardian, Innovator, Liberator (Weberian ideal types) |
| **Power paradox** | Most extreme worldviews control the most resources |

## Validation Status

| Test | Result |
|------|--------|
| IMIIRR (5×2 runs) | ICC(2,1) = 0.902 (excellent) |


> **NACHTRAG [P 2026-09-27] — IRREFÜHREND**
> Der gespeicherte G1-Weg mittelt fünf gruppenweise One-way-Koeffizienten; die Bezeichnung ICC(2,1) ist dafür nicht korrekt. Die unabhängige Zweiweg-Nachrechnung mit zwölf Dimensionen als Objekten und zwei Runs je Gruppe ergibt als arithmetisches Gruppenmittel 0,9021014941, ebenfalls gerundet 0,902: Das positive lokale Wiederholungssignal bleibt, aber es ist kein gepoolter Gesamt-ICC und der Rater-/Objekt-/Mittelungs- und Unsicherheitsvertrag muss explizit benannt werden. Der separat bestätigte N15-Befund ICC(3,1)=0,847, ICC(2,k)=0,988 und Mean SD=0,45 bleibt erhalten.
> **Beleg:** `.RESEARCH/_inventur/global/berichte/INVENTUR-WS-N029-ASTRA.md` N029-F22.

| IMIIRR (N=15 independent) | ICC(3,1) = 0.847, Mean SD = 0.45 |
| Cross-modal prediction | 72% confirmed, 0% contradicted (5 groups × 10 predictions) |

> **NACHTRAG [P 2026-09-27] — IRREFÜHREND**
> The linked G5-v2 summary contains36confirmed+13plausible+0contradicted=49rather than50categorized outcomes. The remaining investor outcome and run provenance are not bound; this row is not a complete predictive-validity result.
> **Beleg:** `.RESEARCH/_inventur/global/berichte/INVENTUR-WS-N029.md` D005-Restkontrolle G5/MatchedSample; entsprechende aktuelle Ergebnisberichte und ihre Tabellen/Caveats.
| Expected-discrepancy control | v2 baseline MAE = 0.92; real gap MAE = 0.75 (below baseline) |
| Instance separation effect | v1 MAE 1.42 → v2 MAE 0.75 (−47%) |
| Blinding robustness | r = 0.987 (placeholders vs. fictional names) |


> **NACHTRAG [P 2026-09-27] — WIDERLEGT**
> Für die zwölf abgedruckten A-/B-Ratings ergibt die unabhängige zentrierte Paarrechnung Pearson r=0,9584908030371443 statt 0,987; MAE=0,3333333333, Maximaldifferenz 1 und acht identische Dimensionen bleiben erhalten. Die hohe Korrelation in dieser einen GH_risk-Paarbeobachtung ist kein Äquivalenztest, keine Varianzkomponentenschätzung und kein Nachweis allgemeiner oder kausaler Irrelevanz der Anonymisierung; ein anderer historischer Input wäre zuerst zu binden.
> **Beleg:** `.RESEARCH/_inventur/global/berichte/INVENTUR-WS-N029-ASTRA.md` N029-F25.

| Aggregation-synthesis comparison | r = 0.623 with systematic amplification (71.7%) |
| PCA | 5 components, 80% variance explained |
| HDBSCAN | No natural clusters (confirms Weberian ideal types) |

> **NACHTRAG [P 2026-09-27] — IRREFÜHREND**
> The stored finite HDBSCAN sweep does not confirm the Weberian ideal types or establish absence of all natural clusters. The KW contrasts describe groups assigned from the same ratings; they are not an independent confirmation of the grouping dimensions or external validity.
> **Beleg:** BN03/BN04 inventory addenda; `.RESEARCH/_inventur/global/berichte/INVENTUR-WS-N029.md` D002.
| Kruskal-Wallis | 6/12 dimensions p < .001 across types |
| Simpson's paradox | Aggregate say-do gap = noise; group-specific gaps substantial |


> **NACHTRAG [P 2026-09-27] — IRREFÜHREND**
> The group MAEs remain descriptive differences between separately generated synthesis profiles. The directly and nonlinearly synthesised total is not an established weighted aggregate of a disjoint, exhaustive role/stance partition; without weights and a valid aggregation identity, neither Simpson reversal nor cancellation or its cause is demonstrated. The reported investor non-finding also does not support an effect in every subgroup.
> **Beleg:** `.RESEARCH/_inventur/global/berichte/INVENTUR-WS-N029-ASTRA.md` N029-F24.


## Repository Structure

```
paper_A/            AI Elite papers (EN + DE, .tex + .pdf)
paper_B/            SWR method papers (EN + DE, .tex + .pdf)
_data_A/            Data collection pipeline
  collect/          57 data collection scripts
  coding/           12 coding scripts
  insert/           38 insert scripts
  tools/            Infrastructure (create_db, extract_blinded, generate_synthesis_unit)
_results_A/         Analysis outputs for Paper A
  de/               13 German validation reports
  en/               12 English validation reports
  n15_opus_independent/  N=15 IMIIRR validation (15 independent runs + analysis)
  figures/          7 figures (PNG + SVG)
  synthesis_units/  54 synthesis units (blinded data corpora)
  synthesen/        Group syntheses + ratings
  translations_en/  29 English translations of older reports
prompts/            Prompt templates v2 (EN + DE)
```

## Data

- **3,132 data points** (1,738 statements + 1,394 actions)
- **100 AI actors**, organized into **15 sociological groups**
- Time period: 2010–2026
- Storage: SQLite database (rebuild with `create_db.py` + insert scripts)

## How to Reproduce

```bash
# 1. Rebuild database
cd _data_A/tools && python create_db.py

# 2. Run data collection and insert scripts as needed, one script or batch at a time
cd ../collect && python collect_altman.py
cd ../insert && python insert_adam_dangelo.py

# 3. Generate synthesis units
cd ../tools && python generate_synthesis_unit.py --all

# 4. Compile papers
cd ../../paper_A && pdflatex KI_Elite_v3_en.tex && pdflatex KI_Elite_v3_en.tex
cd ../paper_B && pdflatex SWR_v4_en.tex && pdflatex SWR_v4_en.tex
```

## Verification & Testing

Run the repository hygiene, metadata, privacy, and manuscript integrity checks from the repository root:

```bash
ruff check --no-cache .
python -B -m compileall -q _data_A _results_A tests paper_A paper_B conftest.py
python -B -m pytest
python -B -m pip install --no-deps --no-build-isolation --dry-run .
```

## Citation

```bibtex
@article{Geiger2026Elite,
  author  = {Geiger, Lukas},
  title   = {What Does the {AI} Elite Think? {A} Synthetic Worldview Reconstruction of the 100 Most Influential {AI} Actors (2010--2026)},
  year    = {2026},
  doi     = {10.5281/zenodo.20686161},
  note    = {Preprint, v8.1}
}

@article{Geiger2026SWR,
  author  = {Geiger, Lukas},
  title   = {Synthetic Worldview Reconstruction ({SWR}): A Methodological Framework for {LLM}-Assisted Group-Level Belief System Analysis},
  year    = {2026},
  doi     = {10.5281/zenodo.20260688},
  note    = {Working paper, v6.1}
}
```

For durable cross-version links, use the concept DOIs `10.5281/zenodo.18736737` (Paper A) and `10.5281/zenodo.18736720` (Paper B).

## Search and Disambiguation

Use the full repository name **research-line/ai-elite-swr** when linking or searching. The project is about **Synthetic Worldview Reconstruction**, **AI Elite worldview analysis**, **LLM-assisted sociology**, **group-level belief system analysis**, and **AI governance sociology**. It is not a generic AI leaderboard, not an AI safety benchmark, and not a commercial trend report.

## Author

**Lukas Geiger** — Independent Researcher, Bernau
ORCID: [0009-0005-7296-1534](https://orcid.org/0009-0005-7296-1534)

## AI Disclosure (Level 5 — Extensive)

Claude Sonnet 4.5 (Anthropic): All 100 individual-level dimensional ratings.
Claude Opus 4.6 (Anthropic): Group-level syntheses, statistical analyses, validation experiments, manuscript support.
Research design, research questions, methodological decisions, interpretation, and all substantive conclusions originate from the author.

## Community & Governance

- Security policy & private vulnerability contact: [`SECURITY.md`](SECURITY.md)
- Contribution workflow & verification steps: [`CONTRIBUTING.md`](CONTRIBUTING.md)
- Code of Conduct: [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md)
- Release & maintenance history: [`CHANGELOG.md`](CHANGELOG.md)

## License

CC-BY 4.0 ([`LICENSE`](LICENSE), [`NOTICE`](NOTICE))

---

## Haftung / Liability

Dieses Projekt ist eine **unentgeltliche Open-Source-Schenkung** im Sinne der §§ 516 ff. BGB. Die Haftung des Urhebers ist gemäß **§ 521 BGB** auf **Vorsatz und grobe Fahrlässigkeit** beschränkt. Ergänzend gelten die Haftungsausschlüsse aus GPL-3.0 / MIT / Apache-2.0 §§ 15–16 (je nach gewählter Lizenz).

Nutzung auf eigenes Risiko. Keine Wartungszusage, keine Verfügbarkeitsgarantie, keine Gewähr für Fehlerfreiheit oder Eignung für einen bestimmten Zweck.

This project is an unpaid open-source donation. Liability is limited to intent and gross negligence (§ 521 German Civil Code). Use at your own risk. No warranty, no maintenance guarantee, no fitness-for-purpose assumed.

