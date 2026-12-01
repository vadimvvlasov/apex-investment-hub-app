# Block G: evidence tables (RESEARCH — optimistic, survivorship-biased; not product data)

Protocol pr-0.3. Primary objective (pre-registered, §5.2): `cagr_over_maxdd`. Configurations evaluated in this block: **14**; evaluated in total (all blocks): **755**. No result here is proof of an edge (`00` §12.2) and no value is recommended. Results are optimistic and survivorship-biased (U0 = current S&P 500 + S&P 400 constituents).

Plateau test (§5.3): (a) primary within 20 % of the block best or inside its 95 % bootstrap interval; (b) >= 75 % of grid neighbours also meet (a); (c) same sign in >= 4 of 5 folds. `ins.` = `insufficient sample` (< 30 events/trades), never counted as pass. `nb` = neighbours evaluated. Portfolio blocks R and G have no bootstrap interval, so (a) uses the 20 % band only. A configuration with 0 neighbours is `n/a` for (b).

## Instability and walk-forward (§4.3, §5.4)

Spearman rank correlation of configuration rankings between consecutive folds (flag `unstable` if < 0.3): fold1->fold2: 0.530 (ok); fold2->fold3: 0.156 (unstable); fold3->fold4: 0.130 (unstable); fold4->fold5: -0.574 (unstable)

| fold | validation window | train-best run | train primary | its validation primary | validation rank (share of configs below) | train-best below validation median |
|---|---|---|---|---|---|---|
| 1 | 2008-01-01..2009-12-31 | #743 `d200/pyhl1` | -0.0009 | -0.4659 | 0.21 | yes |
| 2 | 2010-01-01..2011-12-31 | #742 `d200/pyhl0` | -0.0194 | 0.0041 | 0.43 | yes |
| 3 | 2012-01-01..2013-12-31 | #742 `d200/pyhl0` | -0.0154 | 1.4485 | 0.00 | yes |
| 4 | 2014-01-01..2015-12-31 | #748 `breadth60/pyhl0` | 0.0851 | -0.0534 | 0.00 | yes |
| 5 | 2016-01-01..2017-12-31 | #748 `breadth60/pyhl0` | 0.0694 | 0.9618 | 0.64 | no |

Walk-forward = the list of per-fold validation results of the train-best configuration (not a pooled re-computation).

## Plateau summary

- Block best by primary (dev): #748 `breadth60/pyhl0` = 0.1075
- **Best configuration is flagged `isolated peak`** (fails (b) and/or (c)).
- Configurations meeting all of (a), (b), (c): 1 of 14.

## All configurations (development period 2000-01..2017-12)

| run | label | n | primary (dev) | 95% interval | f1 | f2 | f3 | f4 | f5 | a | nb | (b) | (c) | robust | gross CAGR | net CAGR | maxDD | top5 share | concentrated | ex-top5 exp R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| #738 | `none/pyhl0` | 586 | 0.0552 | - | -0.3743 | 0.1472 | 2.3171 | 0.0092 | 0.9964 | no | 0 | n/a | yes | no | 0.0341 | 0.0200 | -0.3614 | 0.8449 | `concentrated` | 0.0303 |
| #739 | `none/pyhl1` | 483 | 0.0416 | - | -0.4838 | -0.0306 | 1.9048 | 0.1246 | 0.3637 | no | 0 | n/a | no | no | 0.0240 | 0.0125 | -0.3015 | 1.3933 | `concentrated` | 0.0109 |
| #740 | `wk200/pyhl0` | 489 | 0.0682 | - | -0.4482 | 0.1336 | 1.8270 | 0.0093 | 0.9964 | no | 0 | n/a | yes | no | 0.0329 | 0.0215 | -0.3147 | 0.7686 | `concentrated` | 0.0839 |
| #741 | `wk200/pyhl1` | 428 | 0.0500 | - | -0.4575 | -0.0398 | 1.8423 | 0.1249 | 0.3635 | no | 0 | n/a | no | no | 0.0251 | 0.0143 | -0.2856 | 1.2658 | `concentrated` | 0.0151 |
| #742 | `d200/pyhl0` | 527 | 0.0673 | - | -0.2364 | 0.0041 | 1.4485 | -0.0313 | 0.8637 | no | 0 | n/a | no | no | 0.0320 | 0.0193 | -0.2863 | 0.8613 | `concentrated` | 0.0592 |
| #743 | `d200/pyhl1` | 438 | 0.0705 | - | -0.4659 | -0.0534 | 1.5027 | -0.0258 | 0.7987 | no | 0 | n/a | no | no | 0.0269 | 0.0166 | -0.2351 | 1.0333 | `concentrated` | 0.0249 |
| #744 | `tf3/pyhl0` | 583 | 0.0516 | - | -0.3743 | 0.0726 | 2.3164 | 0.0092 | 0.9967 | no | 0 | n/a | yes | no | 0.0330 | 0.0187 | -0.3630 | 0.8694 | `concentrated` | 0.0141 |
| #745 | `tf3/pyhl1` | 485 | 0.0451 | - | -0.4838 | 0.0007 | 1.9048 | 0.1247 | 0.3636 | no | 0 | n/a | yes | no | 0.0248 | 0.0132 | -0.2932 | 1.3310 | `concentrated` | 0.0334 |
| #746 | `breadth50/pyhl0` | 563 | 0.0450 | - | -0.3713 | 0.1101 | 1.7058 | -0.0352 | 1.1675 | no | 1 | yes | no | no | 0.0285 | 0.0151 | -0.3354 | 1.1033 | `concentrated` | 0.0421 |
| #747 | `breadth50/pyhl1` | 464 | 0.0427 | - | -0.4701 | -0.0807 | 2.0199 | -0.0307 | 0.8262 | no | 1 | no | no | no | 0.0227 | 0.0118 | -0.2767 | 1.3689 | `concentrated` | 0.0193 |
| #748 | `breadth60/pyhl0` | 502 | 0.1075 | - | 0.4012 | 0.0249 | 2.9210 | -0.0534 | 0.9618 | yes | 2 | no | yes | no (isolated peak) | 0.0396 | 0.0279 | -0.2596 | 0.6882 | `concentrated` | 0.0729 |
| #749 | `breadth60/pyhl1` | 411 | 0.0826 | - | -0.3222 | -0.0598 | 2.5891 | 0.1023 | 0.3714 | no | 2 | no | no | no | 0.0284 | 0.0179 | -0.2174 | 0.9647 | `concentrated` | 0.0244 |
| #750 | `breadth70/pyhl0` | 465 | 0.1017 | - | 0.1311 | 0.6264 | 2.1231 | 0.1268 | 0.9372 | yes | 1 | yes | yes | yes | 0.0339 | 0.0240 | -0.2365 | 0.7673 | `concentrated` | 0.0479 |
| #751 | `breadth70/pyhl1` | 369 | 0.0676 | - | -0.3211 | 0.3065 | 2.1293 | 0.3585 | 0.5221 | no | 1 | no | yes | no | 0.0250 | 0.0151 | -0.2229 | 1.1192 | `concentrated` | 0.0565 |

## Heat maps (slices through the reference configuration)

