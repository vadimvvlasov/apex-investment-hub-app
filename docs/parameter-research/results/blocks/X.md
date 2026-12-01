# Block X: evidence tables (RESEARCH — optimistic, survivorship-biased; not product data)

Protocol pr-0.3. Primary objective (pre-registered, §5.2): `expectancy_r`. Configurations evaluated in this block: **35**; evaluated in total (all blocks): **755**. No result here is proof of an edge (`00` §12.2) and no value is recommended. Results are optimistic and survivorship-biased (U0 = current S&P 500 + S&P 400 constituents).

Plateau test (§5.3): (a) primary within 20 % of the block best or inside its 95 % bootstrap interval; (b) >= 75 % of grid neighbours also meet (a); (c) same sign in >= 4 of 5 folds. `ins.` = `insufficient sample` (< 30 events/trades), never counted as pass. `nb` = neighbours evaluated. Portfolio blocks R and G have no bootstrap interval, so (a) uses the 20 % band only. A configuration with 0 neighbours is `n/a` for (b).

## Instability and walk-forward (§4.3, §5.4)

Spearman rank correlation of configuration rankings between consecutive folds (flag `unstable` if < 0.3): fold1->fold2: -0.379 (unstable); fold2->fold3: 0.483 (ok); fold3->fold4: 0.411 (ok); fold4->fold5: 0.213 (unstable)

| fold | validation window | train-best run | train primary | its validation primary | validation rank (share of configs below) | train-best below validation median |
|---|---|---|---|---|---|---|
| 1 | 2008-01-01..2009-12-31 | #618 `m2/sma1` | 0.0855 | -0.2588 | 0.71 | no |
| 2 | 2010-01-01..2011-12-31 | #618 `m2/sma1` | 0.0347 | 0.0475 | 0.51 | no |
| 3 | 2012-01-01..2013-12-31 | #622 `m3/donch2` | 0.1340 | 1.1561 | 0.97 | no |
| 4 | 2014-01-01..2015-12-31 | #622 `m3/donch2` | 0.3146 | -0.0861 | 0.80 | no |
| 5 | 2016-01-01..2017-12-31 | #622 `m3/donch2` | 0.2321 | 1.0579 | 0.97 | no |

Walk-forward = the list of per-fold validation results of the train-best configuration (not a pooled re-computation).

## Plateau summary

- Block best by primary (dev): #622 `m3/donch2` = 0.3521
- **Best configuration is flagged `isolated peak`** (fails (b) and/or (c)).
- Configurations meeting all of (a), (b), (c): 0 of 35.

## All configurations (development period 2000-01..2017-12)

| run | label | n | primary (dev) | 95% interval | f1 | f2 | f3 | f4 | f5 | a | nb | (b) | (c) | robust | gross CAGR | net CAGR | maxDD | top5 share | concentrated | ex-top5 exp R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| #613 | `m1/atr5x2` | 694 | 0.0174 | [-0.0918, 0.1188] | -0.3738 | 0.0898 | 0.2294 | -0.2608 | 0.2984 | no | 1 | no | no | no | 0.0218 | -0.0066 | -0.3664 | ins. | - | -0.0391 |
| #614 | `m1/atr5x3` | 662 | 0.0098 | [-0.0829, 0.1211] | -0.3287 | -0.0219 | 0.1267 | -0.2993 | 0.4162 | no | 2 | no | no | no | 0.0176 | -0.0013 | -0.3953 | ins. | - | -0.0506 |
| #615 | `m1/atr5x4` | 600 | 0.0680 | [-0.0331, 0.1741] | -0.3450 | 0.0841 | 0.3033 | -0.0615 | 0.3980 | no | 2 | no | no | no | 0.0289 | 0.0148 | -0.3633 | 1.0839 | `concentrated` | -0.0029 |
| #616 | `m1/atr7x4` | 586 | 0.0977 | [-0.0071, 0.2248] | -0.3040 | 0.0408 | 0.6272 | -0.0458 | 0.4038 | no | 2 | no | no | no | 0.0341 | 0.0200 | -0.3614 | 0.8449 | `concentrated` | 0.0303 |
| #617 | `m1/atr15x4` | 545 | 0.1298 | [-0.0080, 0.2551] | -0.2697 | 0.0338 | 0.7198 | -0.2466 | 0.5704 | no | 1 | no | no | no | 0.0335 | 0.0209 | -0.3552 | 0.7988 | `concentrated` | 0.0623 |
| #618 | `m2/sma1` | 670 | 0.0945 | [-0.0129, 0.1896] | -0.2588 | 0.0475 | 0.1645 | -0.1982 | 0.4930 | no | 1 | no | no | no | 0.0301 | 0.0187 | -0.2926 | 0.8454 | `concentrated` | 0.0421 |
| #619 | `m2/sma2` | 625 | 0.0904 | [-0.0125, 0.2219] | -0.2132 | 0.0552 | 0.3495 | -0.0476 | 0.3012 | no | 2 | no | no | no | 0.0205 | 0.0116 | -0.3403 | 1.6696 | `concentrated` | 0.0206 |
| #620 | `m2/sma3` | 575 | 0.1095 | [0.0062, 0.2252] | -0.1755 | 0.0453 | 0.4234 | -0.1059 | 0.3444 | no | 1 | no | no | no | 0.0228 | 0.0133 | -0.3440 | 1.3719 | `concentrated` | 0.0452 |
| #621 | `m3/donch1` | 582 | 0.0882 | [-0.0162, 0.2133] | -0.3484 | 0.1920 | 0.5641 | -0.2184 | 0.4098 | no | 1 | yes | no | no | 0.0229 | 0.0130 | -0.3516 | 1.5622 | `concentrated` | 0.0018 |
| #622 | `m3/donch2` | 392 | 0.3521 | [0.1482, 0.5861] | -0.1625 | 1.0257 | 1.1561 | -0.0861 | 1.0579 | yes | 1 | no | no | no (isolated peak) | 0.0383 | 0.0311 | -0.3778 | 0.7148 | `concentrated` | 0.2032 |
| #623 | `m4/atr5x2/sma1` | 689 | 0.0179 | [-0.0835, 0.1278] | -0.3766 | 0.0856 | 0.2119 | -0.3355 | 0.3741 | no | 2 | no | no | no | 0.0229 | -0.0050 | -0.3683 | ins. | - | -0.0345 |
| #624 | `m4/atr5x2/sma2` | 676 | 0.0015 | [-0.1086, 0.1185] | -0.3780 | 0.1014 | 0.1807 | -0.3780 | 0.2779 | no | 3 | no | no | no | 0.0204 | -0.0082 | -0.3845 | ins. | - | -0.0553 |
| #625 | `m4/atr5x2/sma3` | 673 | 0.0149 | [-0.0890, 0.1152] | -0.3964 | 0.1147 | 0.2540 | -0.2825 | 0.2417 | no | 2 | no | no | no | 0.0218 | -0.0066 | -0.3662 | ins. | - | -0.0408 |
| #626 | `m4/atr5x3/sma1` | 668 | 0.0230 | [-0.0752, 0.1319] | -0.3546 | -0.0052 | 0.1604 | -0.2368 | 0.4180 | no | 3 | no | no | no | 0.0195 | 0.0025 | -0.3126 | 6.0912 | `concentrated` | -0.0256 |
| #627 | `m4/atr5x3/sma2` | 682 | -0.0251 | [-0.1307, 0.0736] | -0.3489 | -0.0522 | 0.1599 | -0.3234 | 0.3024 | no | 4 | no | no | no | 0.0156 | -0.0030 | -0.4000 | ins. | - | -0.0843 |
| #628 | `m4/atr5x3/sma3` | 664 | 0.0124 | [-0.0879, 0.1135] | -0.3835 | 0.0009 | 0.1537 | -0.2413 | 0.3481 | no | 3 | no | no | no | 0.0199 | 0.0011 | -0.3712 | 15.3686 | `concentrated` | -0.0477 |
| #629 | `m4/atr5x4/sma1` | 688 | 0.0391 | [-0.0458, 0.1327] | -0.2590 | 0.0001 | 0.1729 | -0.1844 | 0.3478 | no | 3 | no | no | no | 0.0249 | 0.0117 | -0.2924 | 1.5219 | `concentrated` | -0.0127 |
| #630 | `m4/atr5x4/sma2` | 676 | 0.0286 | [-0.0583, 0.1245] | -0.2943 | -0.0745 | 0.2183 | -0.1471 | 0.3494 | no | 4 | no | no | no | 0.0146 | 0.0009 | -0.3757 | 17.5271 | `concentrated` | -0.0275 |
| #631 | `m4/atr5x4/sma3` | 635 | 0.0472 | [-0.0484, 0.1567] | -0.3180 | -0.0144 | 0.1690 | -0.0397 | 0.3741 | no | 3 | no | no | no | 0.0205 | 0.0075 | -0.3773 | 2.2353 | `concentrated` | -0.0098 |
| #632 | `m4/atr7x4/sma1` | 686 | 0.0769 | [-0.0071, 0.1544] | -0.2433 | -0.0328 | 0.2359 | -0.1931 | 0.3968 | no | 3 | no | no | no | 0.0298 | 0.0173 | -0.2852 | 0.9910 | `concentrated` | 0.0208 |
| #633 | `m4/atr7x4/sma2` | 664 | 0.0341 | [-0.0637, 0.1439] | -0.2471 | -0.0480 | 0.2165 | -0.0613 | 0.2979 | no | 4 | no | no | no | 0.0143 | 0.0014 | -0.3783 | 10.5877 | `concentrated` | -0.0234 |
| #634 | `m4/atr7x4/sma3` | 627 | 0.0532 | [-0.0479, 0.1735] | -0.2234 | -0.0597 | 0.2406 | -0.0514 | 0.3754 | no | 3 | no | no | no | 0.0187 | 0.0064 | -0.3797 | 2.4114 | `concentrated` | -0.0043 |
| #635 | `m4/atr15x4/sma1` | 670 | 0.0652 | [-0.0346, 0.1658] | -0.2488 | -0.0048 | 0.2038 | -0.2094 | 0.4050 | no | 2 | no | no | no | 0.0279 | 0.0154 | -0.2943 | 1.0983 | `concentrated` | 0.0095 |
| #636 | `m4/atr15x4/sma2` | 640 | 0.0443 | [-0.0514, 0.1402] | -0.1840 | -0.0382 | 0.2770 | -0.1268 | 0.3595 | no | 3 | no | no | no | 0.0177 | 0.0059 | -0.3773 | 2.7145 | `concentrated` | -0.0160 |
| #637 | `m4/atr15x4/sma3` | 620 | 0.0624 | [-0.0372, 0.1625] | -0.2225 | -0.0161 | 0.2428 | -0.1809 | 0.4157 | no | 2 | no | no | no | 0.0183 | 0.0065 | -0.3737 | 2.4094 | `concentrated` | 0.0075 |
| #638 | `m5/atr5x2/donch1` | 709 | 0.0179 | [-0.0939, 0.1277] | -0.3757 | 0.0811 | 0.2635 | -0.2871 | 0.2532 | no | 2 | no | no | no | 0.0218 | -0.0063 | -0.3633 | ins. | - | -0.0373 |
| #639 | `m5/atr5x2/donch2` | 694 | 0.0174 | [-0.0918, 0.1188] | -0.3738 | 0.0898 | 0.2294 | -0.2608 | 0.2984 | no | 2 | no | no | no | 0.0218 | -0.0066 | -0.3664 | ins. | - | -0.0391 |
| #640 | `m5/atr5x3/donch1` | 661 | -0.0018 | [-0.0966, 0.1094] | -0.3619 | -0.0355 | 0.1966 | -0.3258 | 0.3711 | no | 3 | no | no | no | 0.0167 | -0.0007 | -0.3937 | ins. | - | -0.0630 |
| #641 | `m5/atr5x3/donch2` | 647 | 0.0010 | [-0.0895, 0.1049] | -0.3593 | -0.0444 | 0.1351 | -0.2894 | 0.3647 | no | 3 | no | no | no | 0.0176 | -0.0013 | -0.3951 | ins. | - | -0.0610 |
| #642 | `m5/atr5x4/donch1` | 662 | 0.0707 | [-0.0196, 0.1620] | -0.2979 | 0.0581 | 0.3811 | -0.1423 | 0.4380 | no | 3 | no | no | no | 0.0272 | 0.0145 | -0.3441 | 0.9660 | `concentrated` | 0.0120 |
| #643 | `m5/atr5x4/donch2` | 610 | 0.0770 | [-0.0329, 0.1955] | -0.2637 | 0.0642 | 0.2897 | -0.0989 | 0.4152 | no | 3 | no | no | no | 0.0287 | 0.0150 | -0.3683 | 1.0511 | `concentrated` | 0.0056 |
| #644 | `m5/atr7x4/donch1` | 645 | 0.0862 | [-0.0184, 0.1915] | -0.3223 | 0.0531 | 0.5041 | -0.1882 | 0.3713 | no | 3 | no | no | no | 0.0322 | 0.0198 | -0.3538 | 0.7543 | `concentrated` | 0.0202 |
| #645 | `m5/atr7x4/donch2` | 603 | 0.0920 | [-0.0330, 0.1997] | -0.3641 | 0.0792 | 0.5204 | -0.1640 | 0.4996 | no | 3 | no | no | no | 0.0312 | 0.0176 | -0.3560 | 0.9270 | `concentrated` | 0.0210 |
| #646 | `m5/atr15x4/donch1` | 635 | 0.0735 | [-0.0316, 0.1835] | -0.3542 | 0.0941 | 0.4384 | -0.2049 | 0.3569 | no | 2 | no | no | no | 0.0233 | 0.0122 | -0.3566 | 1.4000 | `concentrated` | -0.0004 |
| #647 | `m5/atr15x4/donch2` | 560 | 0.1185 | [-0.0067, 0.2376] | -0.3352 | 0.0764 | 0.5978 | -0.2450 | 0.5887 | no | 2 | no | no | no | 0.0311 | 0.0198 | -0.3584 | 0.8372 | `concentrated` | 0.0504 |

## Heat maps (slices through the reference configuration)

Heat map `atr_period` (rows) x `atr_mult` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| atr_period \ atr_mult | 2 | 3 | 4 |
|---|---|---|---|
| 5 | 0.0174 | 0.0098 | 0.0680 |
| 7 | - | - | 0.0977 |
| 15 | - | - | 0.1298 |

Heat map `atr_period` (rows) x `sma_closes` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| atr_period \ sma_closes | 1 | 2 | 3 |
|---|---|---|---|
| 5 | 0.0680 | - | - |
| 7 | 0.0977 | - | - |
| 15 | 0.1298 | - | - |

Heat map `atr_period` (rows) x `donch_breaks` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| atr_period \ donch_breaks | 1 | 2 |
|---|---|---|
| 5 | 0.0680 | - |
| 7 | 0.0977 | - |
| 15 | 0.1298 | - |

