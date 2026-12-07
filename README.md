# Denver Appointee Pay Bill Fact Check - Council Bill 26-1762 (Machine Readable brief, 2026-12-07)

A claim-by-claim fact check of Heidi Ganahl's December 7, 2026 X post about Denver Council Bill 26-1762, which would reset the salaries of the city's twelve appointed charter officers. Each of the post's six claims is checked against the council record, the salary table in Denver Revised Municipal Code section 18-91, the Office of Human Resources figures presented to the council committee on November 17, 2026, the council's 2026 contingency actions, and May 2025 reporting. Verdict: all six claims are supported; three carry precision notes that change no figure. A second section, added at the requester's direction, tests whether the raises are justified given Denver's finances (market benchmark, internal equity, fiscal capacity, scale translation, retention evidence) and closes with what the data supports, contradicts, and cannot settle. All twelve proposed new salaries were published on November 13, 2026 (Denver Politics transcribing the OHR slide), and the brief prints and checks the full table.

## Contents
- brief-draft.md - the brief
- stats.json - every figure in the brief
- sources.md - per-figure source audit
- verification.md - pre-flight audit record, methods checklist, verification ledger, story gate
- reviewer-notes.md - thesis (recorded before drafting) and challenge list
- charts/ - two data charts (matplotlib)
- hero.png - generated illustration with composited headline
- code/ - audit.py, build_stats.py, verify_independent.py, charts.py, hero_composite.py
- data/ - claims.json (the evidence ledger), audit_output.txt, verify_independent_output.json

## Dependencies (matches code imports, sync gate section 10.3)
- audit.py: standard library only (json, sys, pathlib)
- build_stats.py: standard library only (json, pathlib)
- verify_independent.py: standard library only (json, pathlib)
- charts.py: matplotlib (plus standard library json, pathlib)
- hero_composite.py: Pillow (plus standard library glob)

## Reproduce
python3 code/audit.py && python3 code/build_stats.py && python3 code/verify_independent.py && python3 code/charts.py && python3 code/hero_composite.py

## License
Brief text and derived data products: CC BY 4.0 (see LICENSE). Underlying records are City and County of Denver public records.

## Reuse and citation
Please cite: Machine Readable, "Denver's appointee pay bill: the post's numbers match, and the full target table is public" (2026-12-07), https://github.com/adowlen/denver-appointee-raises-data-brief

Part of Machine Readable: https://adowlen.github.io/machine-readable/
