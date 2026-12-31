# The medical findings in Alabama's law, and the earlier bills that contain them

*Transcript of the passages relied on. Captured 2026-12-30. The originals are held outside this public repo; `original/manifest.json` has their addresses, hashes and sizes.*

Method, redone on 31 December 2026 so that anyone can repeat it (`wordmatch.py` in this folder). Text is taken from each PDF. Page headers, margin line numbers and the numbers in front of each finding are dropped. Capitals and punctuation are ignored, and a hyphenated word counts as two. A word of an Alabama finding counts as matched if it falls inside a run of five or more words that also appears, in the same order, in the other text. The Act's 16 findings total 785 words by this rule.

The first count, on 30 December, gave 799 words and 90%, with looser cleaning. An outside reader got about 91.7% with a separate count. All three agree on the substance.

| Text | Date | Words of Alabama's findings that match |
|---|---|---|
| Iowa H.F. 2272 | introduced 7 Feb 2020 | 91.2% (716 words) |
| Iowa H.F. 193 | 2021 | 91.2% |
| North Carolina S. 514 | filed 5 Apr 2021 | 99.9% |
| Alabama S.B. 219, introduced and engrossed | 2020 | 3.3% |
| Alabama H.B. 1 and S.B. 10, introduced | 2021 | 3.3%, 1.5% |
| Alabama H.B. 266, introduced | 2022 | 100% |

Iowa's bill has the same 16 findings in the same order. The lowest match for any one finding is 70% (the first), and the highest is 100%. This shows shared text. It does not show who wrote it first, or how it reached Alabama. The amended Alabama bills of 2021 were not found.

## `alabama-act-2022.pdf`

Alabama S.B. 184 as enrolled, 2022. <https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2022RS/PrintFiles/SB184-Enr.pdf>
- finding 11: "This unproven, poorly studied series of"
- finding 6: "Some in the medical community are aggressively"
## `alabama-hb266-2022.pdf`

Alabama H.B. 266 as introduced, 2022. <https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2022RS/PrintFiles/HB266-Int.pdf>

## `alabama-sb219-2020.pdf`

Alabama S.B. 219 as introduced, 2020. <https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2020RS/PrintFiles/SB219-Int.pdf>
- for contrast, Alabama's first finding in 2020: "The long-term effects and safety of the"
## `alabama-sb219-2020-engrossed.pdf`

Alabama S.B. 219 as engrossed, 2020. <https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2020RS/PrintFiles/SB219-Eng.pdf>

## `alabama-sb10-2021.pdf`

Alabama S.B. 10 as introduced, 2021. <https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2021RS/PrintFiles/SB10-Int.pdf>

## `alabama-hb1-2021.pdf`

Alabama H.B. 1 as introduced, 2021. <https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2021RS/PrintFiles/HB1-Int.pdf>

## `iowa-hf2272-2020.pdf`

Iowa House File 2272, 2020. <https://www.legis.iowa.gov/docs/publications/LGI/88/HF2272.pdf>
- finding 11: "This unproven, poorly studied series of interventions"
- finding 6: "Some in the medical community are aggressively pushing"
## `iowa-hf2272-history.html`

Iowa Legislature, history of H.F. 2272. <https://www.legis.iowa.gov/legislation/billTracking/billHistory?billName=HF2272&ga=88>
- date: "February 07, 2020"
## `iowa-hf193-2021.pdf`

Iowa House File 193, 2021. <https://www.legis.iowa.gov/docs/publications/LGI/89/HF193.pdf>

## `north-carolina-s514-2021.pdf`

North Carolina Senate Bill 514, filed 5 April 2021. <https://ncleg.gov/Sessions/2021/Bills/Senate/PDF/S514v0.pdf>
- the same, as a recital: "this unproven, poorly studied series of interventions results in numerous"
