# Block R: evidence tables (RESEARCH — optimistic, survivorship-biased; not product data)

Protocol pr-0.3. Primary objective (pre-registered, §5.2): `cagr_over_maxdd`. Configurations evaluated in this block: **90**; evaluated in total (all blocks): **755**. No result here is proof of an edge (`00` §12.2) and no value is recommended. Results are optimistic and survivorship-biased (U0 = current S&P 500 + S&P 400 constituents).

Plateau test (§5.3): (a) primary within 20 % of the block best or inside its 95 % bootstrap interval; (b) >= 75 % of grid neighbours also meet (a); (c) same sign in >= 4 of 5 folds. `ins.` = `insufficient sample` (< 30 events/trades), never counted as pass. `nb` = neighbours evaluated. Portfolio blocks R and G have no bootstrap interval, so (a) uses the 20 % band only. A configuration with 0 neighbours is `n/a` for (b).

## Instability and walk-forward (§4.3, §5.4)

Spearman rank correlation of configuration rankings between consecutive folds (flag `unstable` if < 0.3): fold1->fold2: 0.195 (unstable); fold2->fold3: -0.033 (unstable); fold3->fold4: 0.590 (ok); fold4->fold5: -0.137 (unstable)

| fold | validation window | train-best run | train primary | its validation primary | validation rank (share of configs below) | train-best below validation median |
|---|---|---|---|---|---|---|
| 1 | 2008-01-01..2009-12-31 | #648 `leg0.5/camp1.0/port10.0/day2.0/none` | 0.0336 | -0.3172 | 0.80 | no |
| 2 | 2010-01-01..2011-12-31 | #649 `leg0.5/camp1.0/port10.0/day2.0/target` | -0.0210 | 0.1759 | 0.98 | no |
| 3 | 2012-01-01..2013-12-31 | #649 `leg0.5/camp1.0/port10.0/day2.0/target` | -0.0022 | 1.8745 | 0.11 | yes |
| 4 | 2014-01-01..2015-12-31 | #649 `leg0.5/camp1.0/port10.0/day2.0/target` | 0.0656 | -0.0564 | 0.27 | yes |
| 5 | 2016-01-01..2017-12-31 | #670 `leg0.5/camp2.0/port10.0/day4.0/target` | 0.0750 | 0.5616 | 0.00 | yes |

Walk-forward = the list of per-fold validation results of the train-best configuration (not a pooled re-computation).

## Plateau summary

- Block best by primary (dev): #670 `leg0.5/camp2.0/port10.0/day4.0/target` = 0.0986
- Best configuration passes (b) and (c).
- Configurations meeting all of (a), (b), (c): 6 of 90.

## All configurations (development period 2000-01..2017-12)

| run | label | n | primary (dev) | 95% interval | f1 | f2 | f3 | f4 | f5 | a | nb | (b) | (c) | robust | gross CAGR | net CAGR | maxDD | top5 share | concentrated | ex-top5 exp R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| #648 | `leg0.5/camp1.0/port10.0/day2.0/none` | 847 | 0.0849 | - | -0.3172 | 0.1436 | 1.8256 | -0.0987 | 0.6309 | yes | 4 | yes | no | no | 0.0327 | 0.0207 | -0.2438 | 0.5690 | `concentrated` | 0.0766 |
| #649 | `leg0.5/camp1.0/port10.0/day2.0/target` | 852 | 0.0920 | - | -0.3121 | 0.1759 | 1.8745 | -0.0564 | 0.6303 | yes | 4 | yes | no | no | 0.0342 | 0.0221 | -0.2398 | 0.5362 | `concentrated` | 0.0623 |
| #650 | `leg0.5/camp1.0/port10.0/day2.0/flag` | 857 | 0.0804 | - | -0.3270 | 0.0460 | 2.0854 | -0.0558 | 0.6740 | yes | 4 | no | no | no | 0.0307 | 0.0192 | -0.2391 | 0.6674 | `concentrated` | 0.0575 |
| #651 | `leg0.5/camp1.0/port10.0/day4.0/none` | 841 | 0.0810 | - | -0.3172 | 0.1290 | 1.8958 | -0.1021 | 0.6055 | yes | 5 | yes | no | no | 0.0319 | 0.0197 | -0.2438 | 0.5965 | `concentrated` | 0.0605 |
| #652 | `leg0.5/camp1.0/port10.0/day4.0/target` | 852 | 0.0876 | - | -0.3121 | 0.1595 | 1.9527 | -0.0668 | 0.6047 | yes | 5 | yes | no | no | 0.0333 | 0.0210 | -0.2398 | 0.5631 | `concentrated` | 0.0628 |
| #653 | `leg0.5/camp1.0/port10.0/day4.0/flag` | 862 | 0.0737 | - | -0.3270 | 0.0519 | 2.0715 | -0.0774 | 0.6154 | no | 5 | no | no | no | 0.0295 | 0.0176 | -0.2391 | 0.6596 | `concentrated` | 0.0511 |
| #654 | `leg0.5/camp1.0/port10.0/day6.0/none` | 841 | 0.0810 | - | -0.3172 | 0.1290 | 1.8958 | -0.1021 | 0.6055 | yes | 4 | yes | no | no | 0.0319 | 0.0197 | -0.2438 | 0.5965 | `concentrated` | 0.0605 |
| #655 | `leg0.5/camp1.0/port10.0/day6.0/target` | 852 | 0.0876 | - | -0.3121 | 0.1595 | 1.9527 | -0.0668 | 0.6047 | yes | 4 | yes | no | no | 0.0333 | 0.0210 | -0.2398 | 0.5631 | `concentrated` | 0.0628 |
| #656 | `leg0.5/camp1.0/port10.0/day6.0/flag` | 862 | 0.0737 | - | -0.3270 | 0.0519 | 2.0715 | -0.0774 | 0.6154 | no | 4 | no | no | no | 0.0295 | 0.0176 | -0.2391 | 0.6596 | `concentrated` | 0.0511 |
| #657 | `leg0.5/camp1.0/port20.0/day2.0/none` | 847 | 0.0849 | - | -0.3172 | 0.1436 | 1.8256 | -0.0987 | 0.6309 | yes | 4 | yes | no | no | 0.0327 | 0.0207 | -0.2438 | 0.5690 | `concentrated` | 0.0766 |
| #658 | `leg0.5/camp1.0/port20.0/day2.0/target` | 852 | 0.0920 | - | -0.3121 | 0.1759 | 1.8745 | -0.0564 | 0.6303 | yes | 4 | yes | no | no | 0.0342 | 0.0221 | -0.2398 | 0.5362 | `concentrated` | 0.0623 |
| #659 | `leg0.5/camp1.0/port20.0/day2.0/flag` | 857 | 0.0804 | - | -0.3270 | 0.0460 | 2.0854 | -0.0558 | 0.6740 | yes | 4 | no | no | no | 0.0307 | 0.0192 | -0.2391 | 0.6674 | `concentrated` | 0.0575 |
| #660 | `leg0.5/camp1.0/port20.0/day4.0/none` | 841 | 0.0810 | - | -0.3172 | 0.1290 | 1.8958 | -0.1021 | 0.6055 | yes | 5 | yes | no | no | 0.0319 | 0.0197 | -0.2438 | 0.5965 | `concentrated` | 0.0605 |
| #661 | `leg0.5/camp1.0/port20.0/day4.0/target` | 852 | 0.0876 | - | -0.3121 | 0.1595 | 1.9527 | -0.0668 | 0.6047 | yes | 5 | yes | no | no | 0.0333 | 0.0210 | -0.2398 | 0.5631 | `concentrated` | 0.0628 |
| #662 | `leg0.5/camp1.0/port20.0/day4.0/flag` | 862 | 0.0737 | - | -0.3270 | 0.0519 | 2.0715 | -0.0774 | 0.6154 | no | 5 | no | no | no | 0.0295 | 0.0176 | -0.2391 | 0.6596 | `concentrated` | 0.0511 |
| #663 | `leg0.5/camp1.0/port20.0/day6.0/none` | 841 | 0.0810 | - | -0.3172 | 0.1290 | 1.8958 | -0.1021 | 0.6055 | yes | 4 | yes | no | no | 0.0319 | 0.0197 | -0.2438 | 0.5965 | `concentrated` | 0.0605 |
| #664 | `leg0.5/camp1.0/port20.0/day6.0/target` | 852 | 0.0876 | - | -0.3121 | 0.1595 | 1.9527 | -0.0668 | 0.6047 | yes | 4 | yes | no | no | 0.0333 | 0.0210 | -0.2398 | 0.5631 | `concentrated` | 0.0628 |
| #665 | `leg0.5/camp1.0/port20.0/day6.0/flag` | 862 | 0.0737 | - | -0.3270 | 0.0519 | 2.0715 | -0.0774 | 0.6154 | no | 4 | no | no | no | 0.0295 | 0.0176 | -0.2391 | 0.6596 | `concentrated` | 0.0511 |
| #666 | `leg0.5/camp2.0/port10.0/day2.0/none` | 847 | 0.0849 | - | -0.3172 | 0.1436 | 1.8256 | -0.0987 | 0.6309 | yes | 4 | yes | no | no | 0.0327 | 0.0207 | -0.2438 | 0.5690 | `concentrated` | 0.0766 |
| #667 | `leg0.5/camp2.0/port10.0/day2.0/target` | 826 | 0.0901 | - | -0.3476 | 0.0341 | 2.7523 | 0.3406 | 0.6261 | yes | 4 | yes | yes | yes | 0.0426 | 0.0255 | -0.2827 | 0.6109 | `concentrated` | 0.0884 |
| #668 | `leg0.5/camp2.0/port10.0/day2.0/flag` | 894 | 0.0602 | - | -0.3419 | -0.0443 | 1.3574 | 0.2001 | 0.7000 | no | 4 | no | no | no | 0.0279 | 0.0163 | -0.2706 | 0.7135 | `concentrated` | 0.0447 |
| #669 | `leg0.5/camp2.0/port10.0/day4.0/none` | 841 | 0.0810 | - | -0.3172 | 0.1290 | 1.8958 | -0.1021 | 0.6055 | yes | 5 | yes | no | no | 0.0319 | 0.0197 | -0.2438 | 0.5965 | `concentrated` | 0.0605 |
| #670 | `leg0.5/camp2.0/port10.0/day4.0/target` | 836 | 0.0986 | - | -0.3476 | 0.0267 | 2.9375 | 0.5756 | 0.5616 | yes | 5 | yes | yes | yes | 0.0406 | 0.0279 | -0.2827 | 0.6391 | `concentrated` | 0.0977 |
| #671 | `leg0.5/camp2.0/port10.0/day4.0/flag` | 878 | 0.0465 | - | -0.3419 | -0.0670 | 1.3681 | 0.0071 | 0.5871 | no | 5 | no | no | no | 0.0266 | 0.0126 | -0.2717 | 0.9245 | `concentrated` | 0.0331 |
| #672 | `leg0.5/camp2.0/port10.0/day6.0/none` | 841 | 0.0810 | - | -0.3172 | 0.1290 | 1.8958 | -0.1021 | 0.6055 | yes | 4 | yes | no | no | 0.0319 | 0.0197 | -0.2438 | 0.5965 | `concentrated` | 0.0605 |
| #673 | `leg0.5/camp2.0/port10.0/day6.0/target` | 836 | 0.0986 | - | -0.3476 | 0.0267 | 2.9375 | 0.5756 | 0.5616 | yes | 4 | yes | yes | yes | 0.0406 | 0.0279 | -0.2827 | 0.6391 | `concentrated` | 0.0977 |
| #674 | `leg0.5/camp2.0/port10.0/day6.0/flag` | 878 | 0.0465 | - | -0.3419 | -0.0670 | 1.3681 | 0.0071 | 0.5871 | no | 4 | no | no | no | 0.0266 | 0.0126 | -0.2717 | 0.9245 | `concentrated` | 0.0331 |
| #675 | `leg0.5/camp2.0/port20.0/day2.0/none` | 847 | 0.0849 | - | -0.3172 | 0.1436 | 1.8256 | -0.0987 | 0.6309 | yes | 4 | yes | no | no | 0.0327 | 0.0207 | -0.2438 | 0.5690 | `concentrated` | 0.0766 |
| #676 | `leg0.5/camp2.0/port20.0/day2.0/target` | 826 | 0.0901 | - | -0.3476 | 0.0341 | 2.7523 | 0.3406 | 0.6261 | yes | 4 | yes | yes | yes | 0.0426 | 0.0255 | -0.2827 | 0.6109 | `concentrated` | 0.0884 |
| #677 | `leg0.5/camp2.0/port20.0/day2.0/flag` | 894 | 0.0602 | - | -0.3419 | -0.0443 | 1.3574 | 0.2001 | 0.7000 | no | 4 | no | no | no | 0.0279 | 0.0163 | -0.2706 | 0.7135 | `concentrated` | 0.0447 |
| #678 | `leg0.5/camp2.0/port20.0/day4.0/none` | 841 | 0.0810 | - | -0.3172 | 0.1290 | 1.8958 | -0.1021 | 0.6055 | yes | 5 | yes | no | no | 0.0319 | 0.0197 | -0.2438 | 0.5965 | `concentrated` | 0.0605 |
| #679 | `leg0.5/camp2.0/port20.0/day4.0/target` | 836 | 0.0986 | - | -0.3476 | 0.0267 | 2.9375 | 0.5756 | 0.5616 | yes | 5 | yes | yes | yes | 0.0406 | 0.0279 | -0.2827 | 0.6391 | `concentrated` | 0.0977 |
| #680 | `leg0.5/camp2.0/port20.0/day4.0/flag` | 878 | 0.0465 | - | -0.3419 | -0.0670 | 1.3681 | 0.0071 | 0.5871 | no | 5 | no | no | no | 0.0266 | 0.0126 | -0.2717 | 0.9245 | `concentrated` | 0.0331 |
| #681 | `leg0.5/camp2.0/port20.0/day6.0/none` | 841 | 0.0810 | - | -0.3172 | 0.1290 | 1.8958 | -0.1021 | 0.6055 | yes | 4 | yes | no | no | 0.0319 | 0.0197 | -0.2438 | 0.5965 | `concentrated` | 0.0605 |
| #682 | `leg0.5/camp2.0/port20.0/day6.0/target` | 836 | 0.0986 | - | -0.3476 | 0.0267 | 2.9375 | 0.5756 | 0.5616 | yes | 4 | yes | yes | yes | 0.0406 | 0.0279 | -0.2827 | 0.6391 | `concentrated` | 0.0977 |
| #683 | `leg0.5/camp2.0/port20.0/day6.0/flag` | 878 | 0.0465 | - | -0.3419 | -0.0670 | 1.3681 | 0.0071 | 0.5871 | no | 4 | no | no | no | 0.0266 | 0.0126 | -0.2717 | 0.9245 | `concentrated` | 0.0331 |
| #684 | `leg1.0/camp1.0/port10.0/day2.0/none` | 589 | 0.0667 | - | -0.3807 | 0.1250 | 2.4191 | 0.0093 | 0.9093 | no | 4 | no | yes | no | 0.0367 | 0.0229 | -0.3431 | 0.7642 | `concentrated` | 0.0298 |
| #685 | `leg1.0/camp1.0/port10.0/day2.0/target` | 586 | 0.0740 | - | -0.3763 | 0.1196 | 2.5594 | 0.0501 | 0.9089 | no | 4 | no | yes | no | 0.0388 | 0.0250 | -0.3380 | 0.7034 | `concentrated` | 0.0277 |
| #686 | `leg1.0/camp1.0/port10.0/day2.0/flag` | 585 | 0.0524 | - | -0.3928 | -0.0177 | 2.5165 | 0.0389 | 0.9094 | no | 4 | no | no | no | 0.0328 | 0.0190 | -0.3628 | 0.8897 | `concentrated` | 0.0146 |
| #687 | `leg1.0/camp1.0/port10.0/day4.0/none` | 586 | 0.0552 | - | -0.3743 | 0.1472 | 2.3171 | 0.0092 | 0.9964 | no | 5 | no | yes | no | 0.0341 | 0.0200 | -0.3614 | 0.8449 | `concentrated` | 0.0303 |
| #688 | `leg1.0/camp1.0/port10.0/day4.0/target` | 584 | 0.0628 | - | -0.3708 | 0.1681 | 2.4655 | 0.0500 | 0.9968 | no | 5 | no | yes | no | 0.0364 | 0.0224 | -0.3564 | 0.7596 | `concentrated` | 0.0775 |
| #689 | `leg1.0/camp1.0/port10.0/day4.0/flag` | 594 | 0.0441 | - | -0.3858 | -0.0183 | 2.5179 | 0.0390 | 0.9965 | no | 5 | no | no | no | 0.0308 | 0.0170 | -0.3847 | 0.9710 | `concentrated` | 0.0561 |
| #690 | `leg1.0/camp1.0/port10.0/day6.0/none` | 588 | 0.0552 | - | -0.3743 | 0.1472 | 2.3171 | 0.0092 | 0.9965 | no | 4 | no | yes | no | 0.0341 | 0.0200 | -0.3614 | 0.8448 | `concentrated` | 0.0329 |
| #691 | `leg1.0/camp1.0/port10.0/day6.0/target` | 590 | 0.0628 | - | -0.3708 | 0.1681 | 2.4658 | 0.0501 | 0.9965 | no | 4 | no | yes | no | 0.0364 | 0.0224 | -0.3564 | 0.7596 | `concentrated` | 0.0616 |
| #692 | `leg1.0/camp1.0/port10.0/day6.0/flag` | 600 | 0.0441 | - | -0.3858 | -0.0183 | 2.5179 | 0.0390 | 0.9965 | no | 4 | no | no | no | 0.0308 | 0.0170 | -0.3847 | 0.9710 | `concentrated` | 0.0464 |
| #693 | `leg1.0/camp1.0/port20.0/day2.0/none` | 589 | 0.0667 | - | -0.3807 | 0.1250 | 2.4191 | 0.0093 | 0.9093 | no | 4 | no | yes | no | 0.0367 | 0.0229 | -0.3431 | 0.7642 | `concentrated` | 0.0298 |
| #694 | `leg1.0/camp1.0/port20.0/day2.0/target` | 586 | 0.0740 | - | -0.3763 | 0.1196 | 2.5594 | 0.0501 | 0.9089 | no | 4 | no | yes | no | 0.0388 | 0.0250 | -0.3380 | 0.7034 | `concentrated` | 0.0277 |
| #695 | `leg1.0/camp1.0/port20.0/day2.0/flag` | 585 | 0.0524 | - | -0.3928 | -0.0177 | 2.5165 | 0.0389 | 0.9094 | no | 4 | no | no | no | 0.0328 | 0.0190 | -0.3628 | 0.8897 | `concentrated` | 0.0146 |
| #696 | `leg1.0/camp1.0/port20.0/day4.0/none` | 586 | 0.0552 | - | -0.3743 | 0.1472 | 2.3171 | 0.0092 | 0.9964 | no | 5 | no | yes | no | 0.0341 | 0.0200 | -0.3614 | 0.8449 | `concentrated` | 0.0303 |
| #697 | `leg1.0/camp1.0/port20.0/day4.0/target` | 584 | 0.0628 | - | -0.3708 | 0.1681 | 2.4655 | 0.0500 | 0.9968 | no | 5 | no | yes | no | 0.0364 | 0.0224 | -0.3564 | 0.7596 | `concentrated` | 0.0775 |
| #698 | `leg1.0/camp1.0/port20.0/day4.0/flag` | 594 | 0.0441 | - | -0.3858 | -0.0183 | 2.5179 | 0.0390 | 0.9965 | no | 5 | no | no | no | 0.0308 | 0.0170 | -0.3847 | 0.9710 | `concentrated` | 0.0561 |
| #699 | `leg1.0/camp1.0/port20.0/day6.0/none` | 588 | 0.0552 | - | -0.3743 | 0.1472 | 2.3171 | 0.0092 | 0.9965 | no | 4 | no | yes | no | 0.0341 | 0.0200 | -0.3614 | 0.8448 | `concentrated` | 0.0329 |
| #700 | `leg1.0/camp1.0/port20.0/day6.0/target` | 590 | 0.0628 | - | -0.3708 | 0.1681 | 2.4658 | 0.0501 | 0.9965 | no | 4 | no | yes | no | 0.0364 | 0.0224 | -0.3564 | 0.7596 | `concentrated` | 0.0616 |
| #701 | `leg1.0/camp1.0/port20.0/day6.0/flag` | 600 | 0.0441 | - | -0.3858 | -0.0183 | 2.5179 | 0.0390 | 0.9965 | no | 4 | no | no | no | 0.0308 | 0.0170 | -0.3847 | 0.9710 | `concentrated` | 0.0464 |
| #702 | `leg1.0/camp2.0/port10.0/day2.0/none` | 589 | 0.0667 | - | -0.3807 | 0.1250 | 2.4191 | 0.0093 | 0.9093 | no | 5 | no | yes | no | 0.0367 | 0.0229 | -0.3431 | 0.7642 | `concentrated` | 0.0298 |
| #703 | `leg1.0/camp2.0/port10.0/day2.0/target` | 604 | 0.0639 | - | -0.3965 | 0.0253 | 2.5438 | 0.1055 | 0.9423 | no | 5 | no | yes | no | 0.0326 | 0.0237 | -0.3711 | 0.8054 | `concentrated` | 0.0692 |
| #704 | `leg1.0/camp2.0/port10.0/day2.0/flag` | 626 | 0.0421 | - | -0.3928 | 0.0138 | 2.0669 | 0.1565 | 0.9004 | no | 5 | no | yes | no | 0.0319 | 0.0166 | -0.3941 | 1.0251 | `concentrated` | 0.0271 |
| #705 | `leg1.0/camp2.0/port10.0/day4.0/none` | 586 | 0.0552 | - | -0.3743 | 0.1472 | 2.3171 | 0.0092 | 0.9964 | no | 6 | no | yes | no | 0.0341 | 0.0200 | -0.3614 | 0.8449 | `concentrated` | 0.0303 |
| #706 | `leg1.0/camp2.0/port10.0/day4.0/target` | 610 | 0.0623 | - | -0.3933 | 0.0419 | 2.7037 | 0.0915 | 0.8685 | no | 6 | no | yes | no | 0.0361 | 0.0241 | -0.3874 | 0.8102 | `concentrated` | 0.1003 |
| #707 | `leg1.0/camp2.0/port10.0/day4.0/flag` | 624 | 0.0378 | - | -0.3906 | 0.0264 | 2.0672 | 0.1566 | 0.9864 | no | 6 | no | yes | no | 0.0295 | 0.0157 | -0.4136 | 1.0729 | `concentrated` | 0.0508 |
| #708 | `leg1.0/camp2.0/port10.0/day6.0/none` | 588 | 0.0552 | - | -0.3743 | 0.1472 | 2.3171 | 0.0092 | 0.9965 | no | 5 | no | yes | no | 0.0341 | 0.0200 | -0.3614 | 0.8448 | `concentrated` | 0.0329 |
| #709 | `leg1.0/camp2.0/port10.0/day6.0/target` | 614 | 0.0638 | - | -0.3933 | 0.0419 | 2.7037 | 0.0915 | 0.8675 | no | 5 | no | yes | no | 0.0361 | 0.0247 | -0.3874 | 0.8735 | `concentrated` | 0.0755 |
| #710 | `leg1.0/camp2.0/port10.0/day6.0/flag` | 628 | 0.0397 | - | -0.3906 | 0.0263 | 2.0672 | 0.2060 | 0.9862 | no | 5 | no | yes | no | 0.0310 | 0.0165 | -0.4142 | 1.0308 | `concentrated` | 0.0384 |
| #711 | `leg1.0/camp2.0/port20.0/day2.0/none` | 589 | 0.0667 | - | -0.3807 | 0.1250 | 2.4191 | 0.0093 | 0.9093 | no | 5 | no | yes | no | 0.0367 | 0.0229 | -0.3431 | 0.7642 | `concentrated` | 0.0298 |
| #712 | `leg1.0/camp2.0/port20.0/day2.0/target` | 604 | 0.0639 | - | -0.3965 | 0.0253 | 2.5438 | 0.1055 | 0.9423 | no | 5 | no | yes | no | 0.0326 | 0.0237 | -0.3711 | 0.8054 | `concentrated` | 0.0692 |
| #713 | `leg1.0/camp2.0/port20.0/day2.0/flag` | 626 | 0.0421 | - | -0.3928 | 0.0138 | 2.0669 | 0.1565 | 0.9004 | no | 5 | no | yes | no | 0.0319 | 0.0166 | -0.3941 | 1.0251 | `concentrated` | 0.0271 |
| #714 | `leg1.0/camp2.0/port20.0/day4.0/none` | 586 | 0.0552 | - | -0.3743 | 0.1472 | 2.3171 | 0.0092 | 0.9964 | no | 6 | no | yes | no | 0.0341 | 0.0200 | -0.3614 | 0.8449 | `concentrated` | 0.0303 |
| #715 | `leg1.0/camp2.0/port20.0/day4.0/target` | 610 | 0.0623 | - | -0.3933 | 0.0419 | 2.7037 | 0.0915 | 0.8685 | no | 6 | no | yes | no | 0.0361 | 0.0241 | -0.3874 | 0.8102 | `concentrated` | 0.1003 |
| #716 | `leg1.0/camp2.0/port20.0/day4.0/flag` | 624 | 0.0378 | - | -0.3906 | 0.0264 | 2.0672 | 0.1566 | 0.9864 | no | 6 | no | yes | no | 0.0295 | 0.0157 | -0.4136 | 1.0729 | `concentrated` | 0.0508 |
| #717 | `leg1.0/camp2.0/port20.0/day6.0/none` | 588 | 0.0552 | - | -0.3743 | 0.1472 | 2.3171 | 0.0092 | 0.9965 | no | 5 | no | yes | no | 0.0341 | 0.0200 | -0.3614 | 0.8448 | `concentrated` | 0.0329 |
| #718 | `leg1.0/camp2.0/port20.0/day6.0/target` | 614 | 0.0638 | - | -0.3933 | 0.0419 | 2.7037 | 0.0915 | 0.8675 | no | 5 | no | yes | no | 0.0361 | 0.0247 | -0.3874 | 0.8735 | `concentrated` | 0.0755 |
| #719 | `leg1.0/camp2.0/port20.0/day6.0/flag` | 628 | 0.0397 | - | -0.3906 | 0.0263 | 2.0672 | 0.2060 | 0.9862 | no | 5 | no | yes | no | 0.0310 | 0.0165 | -0.4142 | 1.0308 | `concentrated` | 0.0384 |
| #720 | `leg2.0/camp2.0/port10.0/day2.0/none` | 386 | 0.0376 | - | -0.4221 | 0.1119 | 2.7121 | -0.1368 | 0.9438 | no | 3 | no | no | no | 0.0300 | 0.0160 | -0.4270 | 1.3024 | `concentrated` | 0.0638 |
| #721 | `leg2.0/camp2.0/port10.0/day2.0/target` | 369 | 0.0444 | - | -0.4183 | 0.1099 | 2.8682 | -0.0399 | 0.9441 | no | 3 | no | no | no | 0.0326 | 0.0189 | -0.4269 | 1.0869 | `concentrated` | 0.0114 |
| #722 | `leg2.0/camp2.0/port10.0/day2.0/flag` | 394 | 0.0166 | - | -0.4169 | -0.1095 | 2.3582 | -0.0972 | 0.9437 | no | 3 | no | no | no | 0.0224 | 0.0080 | -0.4827 | 2.4332 | `concentrated` | 0.0225 |
| #723 | `leg2.0/camp2.0/port10.0/day4.0/none` | 403 | 0.0345 | - | -0.4238 | 0.1710 | 2.5518 | 0.2078 | 0.6032 | no | 4 | no | yes | no | 0.0312 | 0.0167 | -0.4836 | 1.3615 | `concentrated` | 0.0154 |
| #724 | `leg2.0/camp2.0/port10.0/day4.0/target` | 404 | 0.0405 | - | -0.4163 | 0.1711 | 2.6031 | 0.2837 | 0.6033 | no | 4 | no | yes | no | 0.0335 | 0.0194 | -0.4795 | 1.1751 | `concentrated` | 0.0346 |
| #725 | `leg2.0/camp2.0/port10.0/day4.0/flag` | 438 | 0.0230 | - | -0.4160 | -0.1037 | 2.5424 | 0.2888 | 0.6032 | no | 4 | no | no | no | 0.0275 | 0.0122 | -0.5309 | 1.9255 | `concentrated` | 0.0736 |
| #726 | `leg2.0/camp2.0/port10.0/day6.0/none` | 411 | 0.0296 | - | -0.4209 | 0.1711 | 2.5518 | 0.2078 | 0.6032 | no | 3 | no | yes | no | 0.0294 | 0.0148 | -0.5003 | 1.4735 | `concentrated` | 0.0274 |
| #727 | `leg2.0/camp2.0/port10.0/day6.0/target` | 404 | 0.0342 | - | -0.4175 | 0.1712 | 2.6033 | 0.2838 | 0.6031 | no | 3 | no | yes | no | 0.0312 | 0.0171 | -0.5004 | 1.2787 | `concentrated` | 0.0352 |
| #728 | `leg2.0/camp2.0/port10.0/day6.0/flag` | 423 | 0.0190 | - | -0.4130 | -0.1037 | 2.5422 | 0.2888 | 0.6031 | no | 3 | no | no | no | 0.0257 | 0.0104 | -0.5461 | 2.1842 | `concentrated` | 0.0256 |
| #729 | `leg2.0/camp2.0/port20.0/day2.0/none` | 386 | 0.0376 | - | -0.4221 | 0.1119 | 2.7121 | -0.1368 | 0.9438 | no | 3 | no | no | no | 0.0300 | 0.0160 | -0.4270 | 1.3024 | `concentrated` | 0.0638 |
| #730 | `leg2.0/camp2.0/port20.0/day2.0/target` | 369 | 0.0444 | - | -0.4183 | 0.1099 | 2.8682 | -0.0399 | 0.9441 | no | 3 | no | no | no | 0.0326 | 0.0189 | -0.4269 | 1.0869 | `concentrated` | 0.0114 |
| #731 | `leg2.0/camp2.0/port20.0/day2.0/flag` | 394 | 0.0166 | - | -0.4169 | -0.1095 | 2.3582 | -0.0972 | 0.9437 | no | 3 | no | no | no | 0.0224 | 0.0080 | -0.4827 | 2.4332 | `concentrated` | 0.0225 |
| #732 | `leg2.0/camp2.0/port20.0/day4.0/none` | 403 | 0.0345 | - | -0.4238 | 0.1710 | 2.5518 | 0.2078 | 0.6032 | no | 4 | no | yes | no | 0.0312 | 0.0167 | -0.4836 | 1.3615 | `concentrated` | 0.0154 |
| #733 | `leg2.0/camp2.0/port20.0/day4.0/target` | 404 | 0.0405 | - | -0.4163 | 0.1711 | 2.6031 | 0.2837 | 0.6033 | no | 4 | no | yes | no | 0.0335 | 0.0194 | -0.4795 | 1.1751 | `concentrated` | 0.0346 |
| #734 | `leg2.0/camp2.0/port20.0/day4.0/flag` | 438 | 0.0230 | - | -0.4160 | -0.1037 | 2.5424 | 0.2888 | 0.6032 | no | 4 | no | no | no | 0.0275 | 0.0122 | -0.5309 | 1.9255 | `concentrated` | 0.0736 |
| #735 | `leg2.0/camp2.0/port20.0/day6.0/none` | 411 | 0.0296 | - | -0.4209 | 0.1711 | 2.5518 | 0.2078 | 0.6032 | no | 3 | no | yes | no | 0.0294 | 0.0148 | -0.5003 | 1.4735 | `concentrated` | 0.0274 |
| #736 | `leg2.0/camp2.0/port20.0/day6.0/target` | 404 | 0.0342 | - | -0.4175 | 0.1712 | 2.6033 | 0.2838 | 0.6031 | no | 3 | no | yes | no | 0.0312 | 0.0171 | -0.5004 | 1.2787 | `concentrated` | 0.0352 |
| #737 | `leg2.0/camp2.0/port20.0/day6.0/flag` | 423 | 0.0190 | - | -0.4130 | -0.1037 | 2.5422 | 0.2888 | 0.6031 | no | 3 | no | no | no | 0.0257 | 0.0104 | -0.5461 | 2.1842 | `concentrated` | 0.0256 |

## Heat maps (slices through the reference configuration)

Heat map `leg_risk` (rows) x `camp_risk` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| leg_risk \ camp_risk | 1 | 2 |
|---|---|---|
| 0.5 | 0.0810 | 0.0810 |
| 1 | 0.0552 | 0.0552 |
| 2 | - | 0.0345 |

Heat map `leg_risk` (rows) x `port_risk` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| leg_risk \ port_risk | 10 | 20 |
|---|---|---|
| 0.5 | 0.0810 | 0.0810 |
| 1 | 0.0552 | 0.0552 |
| 2 | 0.0345 | 0.0345 |

Heat map `leg_risk` (rows) x `daily_risk` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| leg_risk \ daily_risk | 2 | 4 | 6 |
|---|---|---|---|
| 0.5 | 0.0849 | 0.0810 | 0.0810 |
| 1 | 0.0667 | 0.0552 | 0.0552 |
| 2 | 0.0376 | 0.0345 | 0.0296 |

Heat map `camp_risk` (rows) x `port_risk` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| camp_risk \ port_risk | 10 | 20 |
|---|---|---|
| 1 | 0.0552 | 0.0552 |
| 2 | 0.0552 | 0.0552 |

Heat map `camp_risk` (rows) x `daily_risk` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| camp_risk \ daily_risk | 2 | 4 | 6 |
|---|---|---|---|
| 1 | 0.0667 | 0.0552 | 0.0552 |
| 2 | 0.0667 | 0.0552 | 0.0552 |

Heat map `port_risk` (rows) x `daily_risk` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| port_risk \ daily_risk | 2 | 4 | 6 |
|---|---|---|---|
| 10 | 0.0667 | 0.0552 | 0.0552 |
| 20 | 0.0667 | 0.0552 | 0.0552 |

