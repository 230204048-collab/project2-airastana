# Air Astana Group: aircraft grounded while waiting for engines

**Read first:** [memo.pdf](memo.pdf) · [data_note.pdf](data_note.pdf) · [analysis.ipynb](analysis.ipynb)

**The data are simulated**, calibrated to public disclosures. They are not company records.

## 1. Problem
In 2025, 22 unscheduled Pratt & Whitney PW1100G removals grounded up to 13 aircraft in peak season, with about USD 42.3 million of lost EBITDAR. Groundings have eased in 2026 but are expected to reach zero only for summer 2027.

**Question:** did the added spare engines and shop inductions reduce the share of days a PW1100G aircraft is grounded (Q3 2026 vs Q3 2025)?

## 2. Process and bottleneck
`Engine removed → WAIT FOR SHOP SLOT AND REPAIR → spare available → swap at Astana technical centre → aircraft back in service`

**Note: This bottleneck (PW1100G engine repair turnaround and spare shortage) was identified independently from 5 public disclosures and differs from the delay-compensation example in the project brief.**

## 3. Possible reasons
| Reason | Status |
|---|---|
| Not enough shop output (slots and turnaround) | Main candidate, tested together with spares |
| Not enough spare engines to cover the wait | Main candidate, tested together with shop output |
| Engines fail or need inspection faster than planned | Industry-wide cause, outside the airline's control |
| The airline's own swap process or brand operations are slow | Brand difference tested, not found |

## 4. Results
| H0 | Result |
|---|---|
| Same grounded share, PW1100G vs V2500 | Rejected |
| Same engine-grounded share, Q3 2025 vs Q3 2026 | Not rejected (p = 0.089) |
| Same engine-grounded share, FlyArystan vs Air Astana (PW1100G) | Not rejected (p = 0.48) |

## Sources (accessed 12 Dec 2026)
- [FY2025 results](https://www.investegate.co.uk/announcement/rns/air-astana--aira/results-for-the-q4-and-fy-ended-31-december-2025/9472749)
- [Q1 2026 statement](https://ir.airastana.com/media/8deaa6dc667101a/q1_2026_statement_eng.pdf)
- [ch-aviation, H1 2026 and fleet](https://www.ch-aviation.com/news/170442-air-astana-targets-zero-gtf-groundings-in-2027)
- [H1 2026 spare engines (Freedom Broker)](https://fbroker.kz/en/analytics/analytics-article/air-astana-itogi-2-go-kvartala-2026-goda-ru-2)
- [Q3 2026 results](https://uk.advfn.com/stock-market/share-news/Air-Astana-JSC-Q3-and-9M-2026-Results/99686366)

## Reproduce
`python generate_raw.py` creates data_raw.csv. Running analysis.ipynb creates data_clean.csv, chart.png and the test results.
Needs: pandas, numpy, scipy, matplotlib.
