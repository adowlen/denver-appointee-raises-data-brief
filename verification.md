# Verification - Denver appointee pay bill fact check (CB 26-1762), 2026-12-07

Python environment: system python3 (matplotlib and Pillow verified importing at build time).

## Thesis (story gate 13.1, recorded before drafting, in reviewer-notes.md)
Every checkable number in Heidi Ganahl's December 7, 2026 post on Council Bill 26-1762 matches the city's own record, and the two claims that compress a longer story (the contingency drawdown and the May 2025 history) still land on the right totals. The findings support it, with one correction to the thesis's context line discovered in review: the thesis originally said only three of the twelve target salaries are public. That was false (see Review passes). The corrected thesis is the one the published brief carries.

## Pre-flight audit
Script: code/audit.py. Output: data/audit_output.txt. Result: AUDIT PASS (41 checks after the fix loop, including the section 2 scale checks).
- Salary table completeness: exactly the 12 appointed charter officers; current salaries sum to $2,371,238.
- All twelve HR targets are in the ledger (data/claims.json), transcribed from Denver Politics' November 13, 2026 publication of the OHR slide and corroborated by The Badger, November 18, 2026. The twelve slide raise amounts sum to exactly $822,346, HR's total.
- The $100 slide-vs-ordinance discrepancies (Human Services, Community Planning and Development) are recorded in the ledger and disclosed in the brief; they explain why the twelve targets sum to $3,193,684 while ordinance payroll plus the HR total gives $3,193,584.
- General Fund decomposition asserted in the audit: $822,346 - $147,393 - $102,943 = $572,010 (HR's slide share), and the salary-only ceiling with aviation excluded is $674,953.
- Contingency: rounded draws sum to $33,500,000; exact total $33,475,962 and exact final draw $11,675,962 asserted, with the final draw itemization summing to the exact figure.
- Percentages: every percentage is raise dollars over current salary dollars for the same position (unit agreement asserted per position), or dollars over the stated contingency or budget base, labeled at point of use.
- Claim exhaustiveness: all six claims in the post carry a verdict; the audit asserts the six-claim set.

## Methods checklist (Section 3)
- Base rates and exposure: salary figures are annual base salaries from DRMC 18-91, not total earnings; the brief states this and claims nothing about total pay. The Denver Open Data Employee Earnings dataset could not be located (legacy catalog redirects to the ArcGIS hub; no earnings item in the ArcGIS Online or Socrata catalogs), so no earnings-based figure is used anywhere.
- Direction of causality: no causal claim is made in the fact check. Section 2's retention test reports what is public and states plainly what is not; it does not claim the raises will fill any vacancy.
- Category and definition changes: the withdrawn November version of the bill (single adjustment on January 1, 2027) and the refiled version (three allotments) are distinguished wherever phasing is discussed; the December 7 agenda's internal header/body discrepancy on this point is disclosed in claim 1.
- Exact dates: council actions dated from the official December 7, 2026 agenda, the legislative record as reported, and contemporaneous coverage; the one-day source discrepancy on the May 2025 committee step is printed as a range (May 6-7, 2025).
- Small counts: not applicable to the salary table (complete population of 12). Peer airport figures rest on two named secondary figures and are labeled as reported.
- Official definitions: position titles and the contingency definition are the city's own (DRMC 18-91; Denver Charter 2 percent contingency; Fiscal Accountability Rule 1.3 for the reserve target).

## Independent verification
Script: code/verify_independent.py (separate minimal implementation, standard library only). Output: data/verify_independent_output.json. PASS: all checks, including the twelve-target sum, the slide raises summing to the HR total, the exact contingency itemization, and the General Fund decomposition. A second, separately tasked verifier recomputed the brief's nine decisive figures from data/claims.json with its own script and reproduced every one (payroll total, three named raises in dollars and percent, three-raise subtotal and remainder, fully phased total, contingency draws and liability share, finance phased path, 2025 CFO percentage, per-day figure, final-draw named subtotal).

## Review passes and the fix loop
Three review passes ran in parallel on the first full draft:
- Cold reader (story gate): see below.
- Independent verifier: PASS (above).
- Adversarial reviewer: sustained BLOCKING findings, all fixed in one consolidated fix loop before publication:
  1. The draft's claim that only three of the twelve target salaries had been published was false. Denver Politics published all twelve on November 13, 2026, transcribing the OHR slide. The parent verified this directly against the article before fixing. The false framing was retracted in the brief's lede, claims 2 and 4, both closing sections, stats.json, and reviewer-notes.md; the full twelve-row table is now printed in claim 4 and charted.
  2. The summary's "match the primary record" overstated the evidence base. Rewritten to name the actual basis (official agenda plus OHR figures as reported), with the Legistar limitation moved into the introduction.
  3. The Legistar caveat restated as a failed route, not a dead end, since the slide's full transcription was available from a cited source.
  4. "The total is exact" (claim 5) deleted; exact figures $33,475,962 and $11,675,962 printed, sourced to the Finance request as reported by The Badger.
  5. Claim 2's General Fund dispute reconciled as far as the record allows: the $572,010 decomposition and the $674,953 salary-only ceiling printed; the sponsor's characterization (the slide figure "was wrong") restored; the CBS range reconciled as bracketing the General Fund share.
  Non-blocking findings 6-15 were adjudicated individually (count, mechanism, treatment separately) and fixed: claim 1 precision note; agenda header/body and committee-date discrepancies disclosed; December 5 phased General Fund figures and the reported reduce-amendment disclosed; full final-draw itemization printed; the Medium table's finance figure corrected to OHR's pre-compression median with its raise sum ($651,217) computed; $171,000 and $270,000 added to stats.json; the May 6-7, 2025 date printed as a range; voice fixes (editorial sizing deleted, interpretation moved to a labeled section carrying the sponsor's alternative reading, the causal wording on the 2025 pull replaced with sequence); the $100 slide discrepancies disclosed; airport vacancy color attributed.
  No verdict changed in the fix loop: no finding falsified a figure in the post.

## Sync gate (Section 10.3)
- README dependency list matches code imports (standard library for audit, build, and verifier; matplotlib for charts; Pillow for the hero composite).
- Every number in brief-draft.md was cross-checked against stats.json after the final build_stats run, including section 2's derived figures (0.0495 percent of the General Fund, 11.95 median-pay FTE years, 24.2 percent below the finance median, 34.68 percent average appointee raise, 7.91 percent of the merit pool), each of which is also asserted in code/audit.py.
- Dash check: brief-draft.md contains zero em dashes and zero en dashes (programmatic count after the final edit).

## Story gate (Section 13)
- Thesis: above, recorded before drafting in reviewer-notes.md.
- Cold reader: COMPLETED 2026-12-07 (fresh reader, finished brief only, first draft). Its three answers: (1) Point: every checkable number in the post matches the record, even though most new salaries and the bill's own dollar amounts are not public. That matched the recorded thesis in substance, with the "not public" element resting on the error the adversarial pass later falsified. (2) Most memorable number: $516,329, the remainder attributed to the nine supposedly unpublished positions, not the headline $822,346. Under section 13.3 that counted as a story defect requiring a structure pass. (3) Bored or confused point: claim 5's itemized breakdown of the final $11.7 million draw, where pieces summing to $10.775 million plus the fresh 2027 contingency figure read as accounting detail accumulating after the verdict was settled, and the reader lost track of which draw the numbers belonged to.
- Structure pass (figures unchanged by the pass itself; figure corrections came from the adversarial loop, separately): the lede now leads with the $822,346 total and the full-public-table finding; the $516,329 remainder framing was dropped entirely once the full table was published (the nine raises are itemized in claim 4 and sum with the named three to the total); claim 5's itemization was compressed to one sentence carrying the now-complete exact itemization. Story gate PASS after the structure pass.
- Human-scale conversion: headline section carries one, labeled derived ($822,346 a year is $2,253.00 per day); section 2 carries the fuller scale translations in both directions.

## Section 2 verification (justification tests, added 2026-12-07)
- Market benchmark: OHR survey design and medians from the November 13, 2026 transcription; peer airport figures (Atlanta $475,000, Chicago about $360,000) are secondary (Providence Journal, November 2026) and labeled as reported. Peer-city CFO actuals: UNVERIFIED, flagged in the brief; no peer CFO salary is printed.
- Internal equity: cumulative 2022-2026 percentages are OHR's own slide figures; the 2027 merit figure (2 percent, $10.4 million) is from the mayor's 2027 budget deck (denvergov.org) and adopted-budget reporting; the 2.4 percent pay-table adjustment is OHR Classification Notice No. 1871 (denvergov.org). Median and average pay ($68,826 / $71,877) are a third-party aggregation of city payroll (govsalaries.com), labeled at every use; every furlough-day and FTE translation is derived from those labeled figures at 260 paid days.
- Fiscal capacity: General Fund appropriations from the 2027 Long Bill as reported by Denver Politics ($1,661,272,824); reserve policy from Fiscal Accountability Rule 1.3 (denvergov.org, primary); reserve levels from the mayor's May 2025 statements, August 2025 staff projections, and the 2027 budget deck, each attributed.
- Retention: vacancy facts attributed to the committee record as reported and to named secondary sources; the absence of public evidence for the other ten positions is stated as a finding, not filled in.
- The $10 million expected furlough savings figure is flagged unverified against a primary source in the brief, in sources.md, and in stats.json.

## Hero check
hero.png was viewed after compositing in the first build: generated council-chamber illustration, headline composited and legible, all lines inside the frame. The headline text ("6 of 6 claims match the record / $822,346 in raises, checked to the dollar") remains accurate after the fix loop and section 2; no recompositing was needed. Source art in hero_source/.

## Chart check
Chart 1 was rebuilt in the fix loop to show all twelve targets (current vs HR target, horizontal bars) and viewed after rendering: labels and value annotations are legible, and the legend does not overlap any bar or annotation in the final render. Chart 2 (contingency draws) was viewed in the first build and is unchanged.

## Privacy check
The brief names public officials and a public poster only in their public roles (the post's author, the mayor, the bill's sponsor). No private individual, address, or contact detail appears anywhere in the package.
