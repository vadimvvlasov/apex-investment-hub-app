# Block C: evidence tables (RESEARCH — optimistic, survivorship-biased; not product data)

Protocol pr-0.3. Primary objective (pre-registered, §5.2): `expectancy_r`. Configurations evaluated in this block: **108**; evaluated in total (all blocks): **755**. No result here is proof of an edge (`00` §12.2) and no value is recommended. Results are optimistic and survivorship-biased (U0 = current S&P 500 + S&P 400 constituents).

Plateau test (§5.3): (a) primary within 20 % of the block best or inside its 95 % bootstrap interval; (b) >= 75 % of grid neighbours also meet (a); (c) same sign in >= 4 of 5 folds. `ins.` = `insufficient sample` (< 30 events/trades), never counted as pass. `nb` = neighbours evaluated. Portfolio blocks R and G have no bootstrap interval, so (a) uses the 20 % band only. A configuration with 0 neighbours is `n/a` for (b).

## Instability and walk-forward (§4.3, §5.4)

Spearman rank correlation of configuration rankings between consecutive folds (flag `unstable` if < 0.3): fold1->fold2: -0.400 (unstable); fold2->fold3: -0.096 (unstable); fold3->fold4: -0.166 (unstable); fold4->fold5: -0.370 (unstable)

| fold | validation window | train-best run | train primary | its validation primary | validation rank (share of configs below) | train-best below validation median |
|---|---|---|---|---|---|---|
| 1 | 2008-01-01..2009-12-31 | #265 `defA/sig3/off0.25/stop/exp5` | 0.1953 | ins. | ins. | yes |
| 2 | 2010-01-01..2011-12-31 | #265 `defA/sig3/off0.25/stop/exp5` | 0.1763 | 0.2924 | 0.77 | no |
| 3 | 2012-01-01..2013-12-31 | #265 `defA/sig3/off0.25/stop/exp5` | 0.2073 | 0.3714 | 0.64 | no |
| 4 | 2014-01-01..2015-12-31 | #229 `defA/sig1/off0.25/stop/exp5` | 0.2622 | -0.0158 | 0.44 | yes |
| 5 | 2016-01-01..2017-12-31 | #265 `defA/sig3/off0.25/stop/exp5` | 0.2340 | -0.0996 | 0.02 | yes |

Walk-forward = the list of per-fold validation results of the train-best configuration (not a pooled re-computation).

## Plateau summary

- Block best by primary (dev): #282 `defB/sig1/off0.1/next_open/exp20` = 0.1982
- Best configuration passes (b) and (c).
- Configurations meeting all of (a), (b), (c): 4 of 108.

## All configurations (development period 2000-01..2017-12)

| run | label | n | primary (dev) | 95% interval | f1 | f2 | f3 | f4 | f5 | a | nb | (b) | (c) | robust | gross CAGR | net CAGR | maxDD | top5 share | concentrated | ex-top5 exp R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| #217 | `defA/sig1/off0.0/stop/exp5` | 402 | 0.1887 | [0.0532, 0.3312] | ins. | 0.3544 | 0.3064 | 0.2521 | 0.0345 | yes | 3 | no | no | no | 0.0356 | 0.0257 | -0.2418 | 0.7905 | `concentrated` | 0.0889 |
| #218 | `defA/sig1/off0.0/stop/exp10` | 405 | 0.1466 | [-0.0154, 0.2890] | ins. | 0.2401 | 0.3617 | 0.2836 | 0.0138 | yes | 4 | yes | no | no | 0.0321 | 0.0221 | -0.2250 | 0.8850 | `concentrated` | 0.0519 |
| #219 | `defA/sig1/off0.0/stop/exp20` | 422 | 0.1499 | [0.0236, 0.2946] | ins. | 0.2573 | 0.3021 | 0.2456 | 0.0998 | yes | 3 | no | no | no | 0.0325 | 0.0221 | -0.2248 | 0.8767 | `concentrated` | 0.0580 |
| #220 | `defA/sig1/off0.0/next_open/exp5` | 329 | 0.1200 | [-0.0120, 0.2672] | ins. | 0.4442 | 0.4827 | 0.0456 | -0.0192 | yes | 3 | no | no | no | 0.0250 | 0.0160 | -0.1853 | 0.8742 | `concentrated` | 0.0404 |
| #221 | `defA/sig1/off0.0/next_open/exp10` | 365 | 0.1155 | [-0.0241, 0.2670] | ins. | 0.3640 | 0.3962 | 0.0112 | -0.0461 | yes | 4 | yes | no | no | 0.0230 | 0.0139 | -0.2014 | 1.2589 | `concentrated` | 0.0229 |
| #222 | `defA/sig1/off0.0/next_open/exp20` | 393 | 0.1161 | [-0.0193, 0.2564] | ins. | 0.3768 | 0.1983 | 0.1697 | 0.0108 | yes | 3 | yes | no | no | 0.0212 | 0.0111 | -0.2085 | 1.6211 | `concentrated` | 0.0302 |
| #223 | `defA/sig1/off0.1/stop/exp5` | 381 | 0.1827 | [0.0195, 0.3198] | ins. | 0.2724 | 0.2930 | 0.2433 | 0.0651 | yes | 4 | yes | no | no | 0.0382 | 0.0287 | -0.2322 | 0.6594 | `concentrated` | 0.0799 |
| #224 | `defA/sig1/off0.1/stop/exp10` | 399 | 0.1475 | [0.0051, 0.2965] | ins. | 0.3458 | 0.3410 | 0.0932 | 0.0335 | yes | 5 | yes | no | no | 0.0302 | 0.0209 | -0.2210 | 0.9258 | `concentrated` | 0.0520 |
| #225 | `defA/sig1/off0.1/stop/exp20` | 406 | 0.1375 | [0.0029, 0.2632] | ins. | 0.3537 | 0.2456 | 0.0627 | 0.1035 | yes | 4 | yes | no | no | 0.0310 | 0.0209 | -0.2324 | 0.8939 | `concentrated` | 0.0435 |
| #226 | `defA/sig1/off0.1/next_open/exp5` | 315 | 0.1578 | [0.0313, 0.2952] | ins. | 0.3687 | 0.4315 | 0.1699 | 0.1013 | yes | 4 | yes | no | no | 0.0250 | 0.0169 | -0.1740 | 0.8493 | `concentrated` | 0.0763 |
| #227 | `defA/sig1/off0.1/next_open/exp10` | 357 | 0.1323 | [-0.0219, 0.2912] | ins. | 0.4024 | 0.2797 | 0.1223 | -0.0389 | yes | 5 | yes | no | no | 0.0241 | 0.0152 | -0.1987 | 1.2664 | `concentrated` | 0.0315 |
| #228 | `defA/sig1/off0.1/next_open/exp20` | 389 | 0.1146 | [-0.0285, 0.2536] | ins. | 0.4006 | 0.1956 | 0.0591 | 0.0457 | yes | 4 | yes | no | no | 0.0226 | 0.0133 | -0.2099 | 1.4377 | `concentrated` | 0.0216 |
| #229 | `defA/sig1/off0.25/stop/exp5` | 345 | 0.1925 | [0.0379, 0.3710] | ins. | 0.4116 | 0.5146 | -0.0158 | 0.0956 | yes | 3 | yes | no | no | 0.0406 | 0.0316 | -0.2246 | 0.6273 | `concentrated` | 0.0812 |
| #230 | `defA/sig1/off0.25/stop/exp10` | 369 | 0.1624 | [0.0239, 0.2917] | ins. | 0.4176 | 0.3859 | 0.0060 | 0.1075 | yes | 4 | yes | no | no | 0.0329 | 0.0240 | -0.2246 | 0.8021 | `concentrated` | 0.0634 |
| #231 | `defA/sig1/off0.25/stop/exp20` | 395 | 0.1650 | [0.0340, 0.3180] | ins. | 0.4286 | 0.3207 | -0.0249 | 0.2039 | yes | 3 | yes | no | no | 0.0328 | 0.0236 | -0.2345 | 0.7881 | `concentrated` | 0.0770 |
| #232 | `defA/sig1/off0.25/next_open/exp5` | 281 | 0.1574 | [0.0252, 0.3046] | ins. | 0.3249 | 0.4635 | 0.2417 | 0.1585 | yes | 3 | yes | no | no | 0.0312 | 0.0234 | -0.1710 | 0.6712 | `concentrated` | 0.0589 |
| #233 | `defA/sig1/off0.25/next_open/exp10` | 330 | 0.1396 | [-0.0097, 0.2999] | ins. | 0.3318 | 0.2919 | 0.1963 | -0.0005 | yes | 4 | yes | no | no | 0.0273 | 0.0187 | -0.2002 | 0.9517 | `concentrated` | 0.0376 |
| #234 | `defA/sig1/off0.25/next_open/exp20` | 378 | 0.0995 | [-0.0395, 0.2195] | ins. | 0.2387 | 0.2245 | -0.0644 | 0.1208 | yes | 3 | yes | no | no | 0.0286 | 0.0190 | -0.2178 | 0.8811 | `concentrated` | 0.0128 |
| #235 | `defA/sig2/off0.0/stop/exp5` | 397 | 0.0502 | [-0.0781, 0.1801] | ins. | 0.1850 | 0.3285 | 0.0595 | -0.0198 | no | 4 | no | no | no | 0.0166 | 0.0066 | -0.2476 | 2.7118 | `concentrated` | -0.0479 |
| #236 | `defA/sig2/off0.0/stop/exp10` | 407 | 0.0462 | [-0.0907, 0.1759] | ins. | 0.1731 | 0.2681 | 0.0500 | -0.0122 | no | 5 | no | no | no | 0.0161 | 0.0063 | -0.2449 | 2.9164 | `concentrated` | -0.0496 |
| #237 | `defA/sig2/off0.0/stop/exp20` | 419 | 0.0617 | [-0.0823, 0.1819] | ins. | 0.2512 | 0.3246 | -0.0214 | -0.0573 | no | 4 | yes | no | no | 0.0167 | 0.0065 | -0.2511 | 2.8341 | `concentrated` | -0.0256 |
| #238 | `defA/sig2/off0.0/next_open/exp5` | 329 | 0.0565 | [-0.0824, 0.1831] | ins. | 0.1426 | 0.1330 | 0.0332 | -0.0170 | no | 4 | no | no | no | 0.0145 | 0.0062 | -0.1936 | 2.8045 | `concentrated` | -0.0503 |
| #239 | `defA/sig2/off0.0/next_open/exp10` | 356 | 0.0454 | [-0.0804, 0.1624] | ins. | 0.1905 | 0.0959 | -0.1293 | 0.0065 | no | 5 | yes | no | no | 0.0157 | 0.0063 | -0.1953 | 2.8549 | `concentrated` | -0.0495 |
| #240 | `defA/sig2/off0.0/next_open/exp20` | 384 | 0.1224 | [-0.0255, 0.2800] | ins. | 0.2699 | 0.2159 | -0.0351 | 0.1345 | yes | 4 | yes | no | no | 0.0253 | 0.0151 | -0.2145 | 1.1853 | `concentrated` | 0.0310 |
| #241 | `defA/sig2/off0.1/stop/exp5` | 380 | 0.0456 | [-0.0998, 0.1823] | ins. | 0.1290 | 0.3065 | -0.0025 | 0.0146 | no | 5 | no | no | no | 0.0177 | 0.0075 | -0.2317 | 2.3342 | `concentrated` | -0.0481 |
| #242 | `defA/sig2/off0.1/stop/exp10` | 401 | 0.0504 | [-0.0909, 0.1699] | ins. | 0.2217 | 0.2538 | -0.0457 | -0.0023 | no | 6 | no | no | no | 0.0159 | 0.0064 | -0.2354 | 2.8162 | `concentrated` | -0.0391 |
| #243 | `defA/sig2/off0.1/stop/exp20` | 412 | 0.0974 | [-0.0336, 0.2337] | ins. | 0.2627 | 0.3364 | 0.0163 | -0.0254 | yes | 5 | no | no | no | 0.0213 | 0.0108 | -0.2409 | 1.6971 | `concentrated` | 0.0096 |
| #244 | `defA/sig2/off0.1/next_open/exp5` | 310 | 0.0554 | [-0.0887, 0.2099] | ins. | 0.2379 | 0.1881 | -0.1792 | 0.0667 | no | 5 | yes | no | no | 0.0155 | 0.0068 | -0.1814 | 2.4600 | `concentrated` | -0.0438 |
| #245 | `defA/sig2/off0.1/next_open/exp10` | 337 | 0.0865 | [-0.0632, 0.2394] | ins. | 0.2643 | 0.1094 | 0.0492 | 0.0252 | yes | 6 | no | no | no | 0.0169 | 0.0080 | -0.2131 | 2.2279 | `concentrated` | -0.0124 |
| #246 | `defA/sig2/off0.1/next_open/exp20` | 379 | 0.0888 | [-0.0377, 0.2348] | ins. | 0.2754 | 0.2063 | -0.1585 | 0.0154 | yes | 5 | yes | no | no | 0.0259 | 0.0158 | -0.2176 | 1.1258 | `concentrated` | -0.0037 |
| #247 | `defA/sig2/off0.25/stop/exp5` | 345 | 0.0798 | [-0.0624, 0.2246] | ins. | 0.1810 | 0.3525 | 0.0196 | 0.0503 | yes | 4 | no | no | no | 0.0118 | 0.0034 | -0.2026 | 4.6770 | `concentrated` | -0.0102 |
| #248 | `defA/sig2/off0.25/stop/exp10` | 375 | 0.0644 | [-0.0759, 0.2084] | ins. | 0.1094 | 0.2179 | 0.0009 | 0.1048 | no | 5 | yes | no | no | 0.0121 | 0.0033 | -0.2153 | 5.3298 | `concentrated` | -0.0271 |
| #249 | `defA/sig2/off0.25/stop/exp20` | 395 | 0.1051 | [-0.0097, 0.2430] | ins. | 0.2629 | 0.2980 | -0.0432 | 0.0788 | yes | 4 | yes | no | no | 0.0199 | 0.0098 | -0.2185 | 1.8098 | `concentrated` | 0.0193 |
| #250 | `defA/sig2/off0.25/next_open/exp5` | 287 | 0.0738 | [-0.0725, 0.2110] | ins. | 0.2289 | 0.1452 | -0.0385 | 0.1000 | yes | 4 | yes | no | no | 0.0178 | 0.0097 | -0.1661 | 1.8262 | `concentrated` | -0.0403 |
| #251 | `defA/sig2/off0.25/next_open/exp10` | 332 | 0.0776 | [-0.0512, 0.2320] | ins. | 0.2160 | 0.2171 | 0.0390 | 0.0296 | yes | 5 | yes | no | no | 0.0136 | 0.0048 | -0.1989 | 3.6175 | `concentrated` | -0.0215 |
| #252 | `defA/sig2/off0.25/next_open/exp20` | 358 | 0.0737 | [-0.0625, 0.2312] | ins. | 0.1900 | 0.1253 | -0.0071 | 0.0162 | yes | 4 | yes | no | no | 0.0247 | 0.0146 | -0.2021 | 1.3379 | `concentrated` | -0.0274 |
| #253 | `defA/sig3/off0.0/stop/exp5` | 372 | 0.0913 | [-0.0559, 0.2374] | ins. | 0.2326 | 0.2345 | -0.0130 | -0.0798 | yes | 3 | no | no | no | 0.0248 | 0.0150 | -0.1879 | 1.2127 | `concentrated` | 0.0007 |
| #254 | `defA/sig3/off0.0/stop/exp10` | 387 | 0.0705 | [-0.0583, 0.2119] | ins. | 0.2694 | 0.1245 | 0.0369 | -0.0570 | no | 4 | no | no | no | 0.0232 | 0.0128 | -0.1990 | 1.4135 | `concentrated` | -0.0180 |
| #255 | `defA/sig3/off0.0/stop/exp20` | 393 | 0.0789 | [-0.0448, 0.2306] | ins. | 0.3040 | 0.1788 | -0.0027 | 0.0003 | yes | 3 | no | no | no | 0.0273 | 0.0166 | -0.2095 | 1.1383 | `concentrated` | -0.0157 |
| #256 | `defA/sig3/off0.0/next_open/exp5` | 307 | 0.1685 | [0.0269, 0.3254] | ins. | 0.1787 | 0.3910 | 0.1221 | 0.0333 | yes | 3 | no | no | no | 0.0352 | 0.0264 | -0.1602 | 0.7375 | `concentrated` | 0.0547 |
| #257 | `defA/sig3/off0.0/next_open/exp10` | 340 | 0.1606 | [0.0195, 0.3177] | ins. | 0.4066 | 0.4186 | 0.0758 | 0.0094 | yes | 4 | yes | no | no | 0.0347 | 0.0256 | -0.1866 | 0.7659 | `concentrated` | 0.0523 |
| #258 | `defA/sig3/off0.0/next_open/exp20` | 364 | 0.1284 | [-0.0126, 0.2678] | ins. | 0.3934 | 0.3236 | -0.0037 | 0.0639 | yes | 3 | yes | no | no | 0.0281 | 0.0183 | -0.2246 | 1.0651 | `concentrated` | 0.0266 |
| #259 | `defA/sig3/off0.1/stop/exp5` | 351 | 0.1225 | [-0.0081, 0.2697] | ins. | 0.2783 | 0.2145 | 0.1206 | -0.1088 | yes | 4 | no | no | no | 0.0269 | 0.0174 | -0.1767 | 1.0394 | `concentrated` | 0.0292 |
| #260 | `defA/sig3/off0.1/stop/exp10` | 369 | 0.0719 | [-0.0671, 0.2157] | ins. | 0.2240 | 0.2342 | 0.0629 | -0.1082 | no | 5 | no | no | no | 0.0250 | 0.0151 | -0.1950 | 1.1943 | `concentrated` | -0.0205 |
| #261 | `defA/sig3/off0.1/stop/exp20` | 383 | 0.0863 | [-0.0544, 0.2273] | ins. | 0.3028 | 0.2066 | 0.1243 | 0.0153 | yes | 4 | yes | no | no | 0.0246 | 0.0144 | -0.2176 | 1.2883 | `concentrated` | -0.0097 |
| #262 | `defA/sig3/off0.1/next_open/exp5` | 287 | 0.1686 | [0.0007, 0.3425] | ins. | 0.2030 | 0.3952 | 0.1367 | 0.0235 | yes | 4 | yes | no | no | 0.0347 | 0.0262 | -0.1543 | 0.7055 | `concentrated` | 0.0531 |
| #263 | `defA/sig3/off0.1/next_open/exp10` | 324 | 0.1743 | [0.0257, 0.3305] | ins. | 0.5417 | 0.3800 | 0.0647 | 0.0303 | yes | 5 | yes | no | no | 0.0380 | 0.0289 | -0.1696 | 0.6581 | `concentrated` | 0.0668 |
| #264 | `defA/sig3/off0.1/next_open/exp20` | 353 | 0.1383 | [0.0052, 0.2702] | ins. | 0.5623 | 0.3185 | -0.0411 | 0.0728 | yes | 4 | yes | no | no | 0.0310 | 0.0211 | -0.2026 | 0.8867 | `concentrated` | 0.0365 |
| #265 | `defA/sig3/off0.25/stop/exp5` | 318 | 0.1700 | [0.0173, 0.3249] | ins. | 0.2924 | 0.3714 | 0.2096 | -0.0996 | yes | 3 | yes | no | no | 0.0317 | 0.0229 | -0.1635 | 0.7869 | `concentrated` | 0.0603 |
| #266 | `defA/sig3/off0.25/stop/exp10` | 351 | 0.1716 | [0.0313, 0.3497] | ins. | 0.5241 | 0.3809 | 0.2044 | -0.0751 | yes | 4 | no | no | no | 0.0303 | 0.0214 | -0.1836 | 0.8770 | `concentrated` | 0.0558 |
| #267 | `defA/sig3/off0.25/stop/exp20` | 373 | 0.0858 | [-0.0651, 0.2307] | ins. | 0.5536 | 0.2185 | -0.0465 | -0.0418 | yes | 3 | yes | no | no | 0.0258 | 0.0158 | -0.2144 | 1.1758 | `concentrated` | -0.0109 |
| #268 | `defA/sig3/off0.25/next_open/exp5` | 276 | 0.1375 | [-0.0239, 0.2942] | ins. | 0.0735 | 0.3867 | 0.0961 | 0.0431 | yes | 3 | yes | no | no | 0.0298 | 0.0219 | -0.1633 | 0.8146 | `concentrated` | 0.0177 |
| #269 | `defA/sig3/off0.25/next_open/exp10` | 307 | 0.1129 | [-0.0322, 0.2610] | ins. | 0.2983 | 0.2671 | 0.0506 | -0.0316 | yes | 4 | yes | no | no | 0.0333 | 0.0245 | -0.1643 | 0.7541 | `concentrated` | -0.0013 |
| #270 | `defA/sig3/off0.25/next_open/exp20` | 338 | 0.1283 | [-0.0217, 0.2853] | ins. | 0.5221 | 0.2945 | 0.0492 | -0.0080 | yes | 3 | yes | no | no | 0.0315 | 0.0218 | -0.1996 | 0.8707 | `concentrated` | 0.0252 |
| #271 | `defB/sig1/off0.0/stop/exp5` | 566 | 0.1241 | [0.0056, 0.2562] | -0.1507 | -0.0041 | 0.6538 | -0.0641 | 0.4237 | yes | 3 | yes | no | no | 0.0381 | 0.0248 | -0.3331 | 0.7147 | `concentrated` | 0.0500 |
| #272 | `defB/sig1/off0.0/stop/exp10` | 586 | 0.0977 | [-0.0071, 0.2248] | -0.3040 | 0.0408 | 0.6272 | -0.0458 | 0.4038 | yes | 4 | yes | no | no | 0.0341 | 0.0200 | -0.3614 | 0.8449 | `concentrated` | 0.0303 |
| #273 | `defB/sig1/off0.0/stop/exp20` | 614 | 0.1678 | [0.0325, 0.3042] | -0.1432 | 0.0395 | 0.5554 | -0.1083 | 0.6895 | yes | 3 | yes | no | no | 0.0439 | 0.0300 | -0.3623 | 0.6759 | `concentrated` | 0.0970 |
| #274 | `defB/sig1/off0.0/next_open/exp5` | 502 | 0.1095 | [-0.0016, 0.2419] | ins. | 0.0821 | 0.5012 | -0.1312 | 0.3683 | yes | 3 | yes | no | no | 0.0270 | 0.0152 | -0.2751 | 1.1726 | `concentrated` | 0.0274 |
| #275 | `defB/sig1/off0.0/next_open/exp10` | 554 | 0.0888 | [-0.0188, 0.2068] | -0.3309 | 0.1274 | 0.3525 | -0.1830 | 0.4579 | yes | 4 | yes | no | no | 0.0250 | 0.0126 | -0.2919 | 1.3194 | `concentrated` | 0.0145 |
| #276 | `defB/sig1/off0.0/next_open/exp20` | 570 | 0.1153 | [-0.0064, 0.2556] | -0.3231 | -0.0482 | 0.4362 | -0.1726 | 0.5726 | yes | 3 | yes | no | no | 0.0321 | 0.0201 | -0.3068 | 0.9029 | `concentrated` | 0.0325 |
| #277 | `defB/sig1/off0.1/stop/exp5` | 542 | 0.0904 | [-0.0303, 0.2154] | -0.3764 | 0.1483 | 0.6098 | -0.2506 | 0.3798 | yes | 4 | yes | no | no | 0.0316 | 0.0178 | -0.3096 | 1.1189 | `concentrated` | 0.0117 |
| #278 | `defB/sig1/off0.1/stop/exp10` | 559 | 0.1102 | [-0.0075, 0.2455] | -0.3916 | 0.1290 | 0.5260 | -0.0645 | 0.4517 | yes | 5 | yes | no | no | 0.0364 | 0.0230 | -0.3393 | 0.8265 | `concentrated` | 0.0384 |
| #279 | `defB/sig1/off0.1/stop/exp20` | 577 | 0.1353 | [0.0279, 0.2614] | -0.4187 | 0.0947 | 0.5648 | -0.0668 | 0.5727 | yes | 4 | yes | no | no | 0.0419 | 0.0290 | -0.3456 | 0.6586 | `concentrated` | 0.0635 |
| #280 | `defB/sig1/off0.1/next_open/exp5` | 476 | 0.1578 | [0.0167, 0.3032] | ins. | 0.0775 | 0.8156 | -0.2273 | 0.4672 | yes | 4 | yes | no | no | 0.0384 | 0.0269 | -0.2453 | 0.9437 | `concentrated` | 0.0538 |
| #281 | `defB/sig1/off0.1/next_open/exp10` | 507 | 0.1356 | [-0.0015, 0.2945] | -0.3160 | 0.1302 | 0.5865 | -0.1537 | 0.4369 | yes | 5 | yes | no | no | 0.0387 | 0.0266 | -0.2719 | 0.9810 | `concentrated` | 0.0322 |
| #282 | `defB/sig1/off0.1/next_open/exp20` | 552 | 0.1982 | [0.0723, 0.3441] | -0.2867 | 0.0191 | 0.6438 | 0.0115 | 0.7416 | yes | 4 | yes | yes | yes | 0.0473 | 0.0354 | -0.2807 | 0.5931 | `concentrated` | 0.1065 |
| #283 | `defB/sig1/off0.25/stop/exp5` | 527 | 0.0738 | [-0.0553, 0.1996] | -0.3535 | 0.0660 | 0.2920 | -0.3159 | 0.4655 | yes | 3 | yes | no | no | 0.0235 | 0.0108 | -0.2908 | 1.8591 | `concentrated` | -0.0073 |
| #284 | `defB/sig1/off0.25/stop/exp10` | 562 | 0.0839 | [-0.0462, 0.2020] | -0.4308 | 0.0871 | 0.4145 | -0.1509 | 0.4353 | yes | 4 | yes | no | no | 0.0183 | 0.0052 | -0.3392 | 3.7925 | `concentrated` | 0.0046 |
| #285 | `defB/sig1/off0.25/stop/exp20` | 561 | 0.1204 | [0.0059, 0.2446] | -0.4253 | 0.1062 | 0.4148 | -0.1734 | 0.7128 | yes | 3 | yes | no | no | 0.0249 | 0.0125 | -0.3477 | 1.2467 | `concentrated` | 0.0518 |
| #286 | `defB/sig1/off0.25/next_open/exp5` | 462 | 0.0931 | [-0.0312, 0.2109] | ins. | -0.0359 | 0.4432 | -0.2368 | 0.4129 | yes | 3 | yes | no | no | 0.0349 | 0.0219 | -0.2429 | 0.9746 | `concentrated` | 0.0066 |
| #287 | `defB/sig1/off0.25/next_open/exp10` | 489 | 0.1459 | [0.0114, 0.2963] | ins. | 0.0485 | 0.4672 | -0.2143 | 0.4335 | yes | 4 | yes | no | no | 0.0421 | 0.0296 | -0.2660 | 0.8046 | `concentrated` | 0.0510 |
| #288 | `defB/sig1/off0.25/next_open/exp20` | 530 | 0.1672 | [0.0482, 0.2921] | ins. | -0.0806 | 0.4144 | -0.1470 | 0.9096 | yes | 3 | yes | no | no | 0.0518 | 0.0396 | -0.2488 | 0.5263 | `concentrated` | 0.0880 |
| #289 | `defB/sig2/off0.0/stop/exp5` | 516 | 0.1392 | [0.0054, 0.2804] | -0.3893 | 0.0015 | 0.4562 | 0.0909 | 0.6516 | yes | 4 | yes | yes | yes | 0.0292 | 0.0176 | -0.3521 | 0.9448 | `concentrated` | 0.0463 |
| #290 | `defB/sig2/off0.0/stop/exp10` | 532 | 0.1363 | [0.0169, 0.2628] | -0.3713 | 0.0736 | 0.4052 | 0.0455 | 0.5289 | yes | 5 | yes | yes | yes | 0.0304 | 0.0176 | -0.3450 | 0.9743 | `concentrated` | 0.0575 |
| #291 | `defB/sig2/off0.0/stop/exp20` | 536 | 0.1241 | [-0.0077, 0.2841] | -0.4023 | 0.0889 | 0.6171 | -0.1004 | 0.3519 | yes | 4 | yes | no | no | 0.0389 | 0.0262 | -0.3332 | 0.8653 | `concentrated` | 0.0193 |
| #292 | `defB/sig2/off0.0/next_open/exp5` | 464 | 0.1207 | [0.0017, 0.2591] | ins. | 0.0476 | 0.2086 | -0.0014 | 0.5681 | yes | 4 | yes | no | no | 0.0253 | 0.0144 | -0.2875 | 1.0862 | `concentrated` | 0.0468 |
| #293 | `defB/sig2/off0.0/next_open/exp10` | 482 | 0.1590 | [0.0315, 0.2945] | ins. | 0.2691 | 0.2371 | 0.0307 | 0.6522 | yes | 5 | yes | no | no | 0.0289 | 0.0174 | -0.3136 | 0.8714 | `concentrated` | 0.0670 |
| #294 | `defB/sig2/off0.0/next_open/exp20` | 519 | 0.1181 | [-0.0099, 0.2484] | ins. | 0.0629 | 0.3537 | 0.0455 | 0.3891 | yes | 4 | yes | no | no | 0.0263 | 0.0142 | -0.3189 | 1.4669 | `concentrated` | 0.0323 |
| #295 | `defB/sig2/off0.1/stop/exp5` | 493 | 0.1695 | [0.0419, 0.3258] | -0.3181 | 0.0109 | 0.3694 | 0.0532 | 0.7885 | yes | 5 | yes | yes | yes | 0.0275 | 0.0166 | -0.3228 | 0.9775 | `concentrated` | 0.0854 |
| #296 | `defB/sig2/off0.1/stop/exp10` | 507 | 0.1558 | [0.0402, 0.2900] | -0.3593 | -0.0095 | 0.3298 | 0.0403 | 0.6499 | yes | 6 | yes | no | no | 0.0289 | 0.0165 | -0.3730 | 1.1014 | `concentrated` | 0.0726 |
| #297 | `defB/sig2/off0.1/stop/exp20` | 536 | 0.1680 | [0.0246, 0.3128] | -0.3252 | 0.1053 | 0.4943 | -0.0566 | 0.5217 | yes | 5 | yes | no | no | 0.0337 | 0.0215 | -0.3675 | 1.0751 | `concentrated` | 0.0753 |
| #298 | `defB/sig2/off0.1/next_open/exp5` | 456 | 0.1241 | [-0.0036, 0.2687] | ins. | 0.0886 | 0.1126 | 0.0685 | 0.4061 | yes | 5 | yes | no | no | 0.0299 | 0.0195 | -0.2250 | 1.0816 | `concentrated` | 0.0251 |
| #299 | `defB/sig2/off0.1/next_open/exp10` | 451 | 0.1385 | [0.0026, 0.2662] | ins. | 0.0790 | 0.1025 | 0.1591 | 0.5621 | yes | 6 | yes | no | no | 0.0349 | 0.0246 | -0.2279 | 0.7368 | `concentrated` | 0.0604 |
| #300 | `defB/sig2/off0.1/next_open/exp20` | 507 | 0.1275 | [0.0028, 0.2701] | ins. | 0.0100 | 0.3946 | 0.0343 | 0.5134 | yes | 5 | yes | no | no | 0.0331 | 0.0212 | -0.2412 | 0.9066 | `concentrated` | 0.0414 |
| #301 | `defB/sig2/off0.25/stop/exp5` | 471 | 0.1762 | [0.0410, 0.3087] | ins. | -0.0225 | 0.2648 | 0.1131 | 0.6427 | yes | 4 | yes | no | no | 0.0437 | 0.0320 | -0.2543 | 0.6242 | `concentrated` | 0.0775 |
| #302 | `defB/sig2/off0.25/stop/exp10` | 503 | 0.1398 | [0.0107, 0.2721] | ins. | 0.0105 | 0.2542 | 0.0552 | 0.5765 | yes | 5 | yes | no | no | 0.0325 | 0.0199 | -0.2786 | 0.9078 | `concentrated` | 0.0615 |
| #303 | `defB/sig2/off0.25/stop/exp20` | 539 | 0.1576 | [0.0201, 0.2813] | ins. | 0.0200 | 0.3877 | 0.0302 | 0.5004 | yes | 4 | yes | no | no | 0.0329 | 0.0199 | -0.2999 | 1.1756 | `concentrated` | 0.0648 |
| #304 | `defB/sig2/off0.25/next_open/exp5` | 428 | 0.1281 | [-0.0050, 0.2919] | ins. | 0.0733 | 0.2447 | -0.0417 | 0.5055 | yes | 4 | yes | no | no | 0.0256 | 0.0156 | -0.2522 | 1.1483 | `concentrated` | 0.0268 |
| #305 | `defB/sig2/off0.25/next_open/exp10` | 450 | 0.1052 | [-0.0303, 0.2287] | ins. | 0.0656 | 0.1321 | 0.0603 | 0.5662 | yes | 5 | yes | no | no | 0.0312 | 0.0201 | -0.2094 | 0.8631 | `concentrated` | 0.0212 |
| #306 | `defB/sig2/off0.25/next_open/exp20` | 488 | 0.1515 | [0.0221, 0.3018] | ins. | -0.0392 | 0.3874 | 0.0300 | 0.6282 | yes | 4 | yes | no | no | 0.0396 | 0.0282 | -0.2168 | 0.6729 | `concentrated` | 0.0589 |
| #307 | `defB/sig3/off0.0/stop/exp5` | 473 | 0.1549 | [0.0145, 0.2985] | ins. | -0.0146 | 0.4349 | -0.2571 | 0.5387 | yes | 3 | yes | no | no | 0.0442 | 0.0328 | -0.2842 | 0.6157 | `concentrated` | 0.0650 |
| #308 | `defB/sig3/off0.0/stop/exp10` | 488 | 0.1694 | [0.0276, 0.3003] | ins. | 0.0399 | 0.4317 | -0.0164 | 0.4253 | yes | 4 | yes | no | no | 0.0414 | 0.0298 | -0.2972 | 0.6636 | `concentrated` | 0.0805 |
| #309 | `defB/sig3/off0.0/stop/exp20` | 477 | 0.1580 | [0.0032, 0.2943] | ins. | 0.1050 | 0.4666 | -0.0573 | 0.5538 | yes | 3 | yes | no | no | 0.0454 | 0.0337 | -0.3019 | 0.5940 | `concentrated` | 0.0646 |
| #310 | `defB/sig3/off0.0/next_open/exp5` | 439 | 0.0987 | [-0.0222, 0.2249] | ins. | -0.0667 | 0.1828 | -0.1129 | 0.5245 | yes | 3 | yes | no | no | 0.0241 | 0.0123 | -0.2170 | 1.1345 | `concentrated` | 0.0311 |
| #311 | `defB/sig3/off0.0/next_open/exp10` | 477 | 0.1018 | [-0.0198, 0.2426] | ins. | -0.0824 | 0.3536 | -0.1761 | 0.4877 | yes | 4 | yes | no | no | 0.0272 | 0.0160 | -0.2246 | 0.8789 | `concentrated` | 0.0297 |
| #312 | `defB/sig3/off0.0/next_open/exp20` | 509 | 0.1502 | [0.0079, 0.2890] | ins. | 0.0136 | 0.2528 | 0.1188 | 0.5220 | yes | 3 | yes | no | no | 0.0314 | 0.0191 | -0.2590 | 0.8424 | `concentrated` | 0.0843 |
| #313 | `defB/sig3/off0.1/stop/exp5` | 456 | 0.1734 | [0.0530, 0.3261] | ins. | 0.0037 | 0.3330 | 0.0452 | 0.5525 | yes | 4 | yes | no | no | 0.0379 | 0.0265 | -0.2611 | 0.6694 | `concentrated` | 0.0858 |
| #314 | `defB/sig3/off0.1/stop/exp10` | 493 | 0.1197 | [-0.0087, 0.2687] | ins. | 0.0305 | 0.3012 | -0.1733 | 0.5607 | yes | 5 | yes | no | no | 0.0351 | 0.0230 | -0.2769 | 0.7417 | `concentrated` | 0.0424 |
| #315 | `defB/sig3/off0.1/stop/exp20` | 503 | 0.1187 | [-0.0227, 0.2711] | ins. | 0.0343 | 0.3673 | -0.1422 | 0.5734 | yes | 4 | yes | no | no | 0.0398 | 0.0275 | -0.3171 | 0.6621 | `concentrated` | 0.0431 |
| #316 | `defB/sig3/off0.1/next_open/exp5` | 419 | 0.1530 | [0.0014, 0.3098] | ins. | -0.0067 | 0.0975 | -0.0585 | 0.6209 | yes | 4 | yes | no | no | 0.0254 | 0.0146 | -0.1858 | 1.0628 | `concentrated` | 0.0735 |
| #317 | `defB/sig3/off0.1/next_open/exp10` | 474 | 0.0541 | [-0.0594, 0.1891] | ins. | -0.0089 | 0.1126 | -0.1074 | 0.2645 | no | 5 | yes | no | no | 0.0245 | 0.0135 | -0.2123 | 1.1557 | `concentrated` | -0.0215 |
| #318 | `defB/sig3/off0.1/next_open/exp20` | 485 | 0.1381 | [0.0011, 0.2695] | ins. | 0.0636 | 0.3393 | -0.0731 | 0.4706 | yes | 4 | yes | no | no | 0.0354 | 0.0239 | -0.2461 | 0.6589 | `concentrated` | 0.0782 |
| #319 | `defB/sig3/off0.25/stop/exp5` | 458 | 0.0923 | [-0.0278, 0.2274] | ins. | -0.0257 | 0.0356 | -0.0385 | 0.5110 | yes | 3 | yes | no | no | 0.0302 | 0.0183 | -0.2702 | 0.9580 | `concentrated` | 0.0099 |
| #320 | `defB/sig3/off0.25/stop/exp10` | 472 | 0.1013 | [-0.0293, 0.2370] | ins. | -0.0098 | 0.1608 | -0.1033 | 0.5119 | yes | 4 | yes | no | no | 0.0174 | 0.0056 | -0.3171 | 2.5964 | `concentrated` | 0.0244 |
| #321 | `defB/sig3/off0.25/stop/exp20` | 493 | 0.1125 | [-0.0070, 0.2635] | ins. | 0.1495 | 0.1657 | -0.0574 | 0.4406 | yes | 3 | yes | no | no | 0.0310 | 0.0188 | -0.2969 | 0.8630 | `concentrated` | 0.0371 |
| #322 | `defB/sig3/off0.25/next_open/exp5` | 413 | 0.1031 | [-0.0327, 0.2357] | ins. | -0.0063 | -0.0520 | 0.0211 | 0.5622 | yes | 3 | no | no | no | 0.0261 | 0.0147 | -0.1641 | 0.9509 | `concentrated` | 0.0174 |
| #323 | `defB/sig3/off0.25/next_open/exp10` | 458 | 0.0659 | [-0.0523, 0.1729] | ins. | 0.0281 | -0.0105 | -0.0462 | 0.2963 | no | 4 | yes | no | no | 0.0188 | 0.0077 | -0.2032 | 2.0830 | `concentrated` | -0.0054 |
| #324 | `defB/sig3/off0.25/next_open/exp20` | 481 | 0.1023 | [-0.0248, 0.2451] | ins. | 0.0459 | 0.2361 | -0.0823 | 0.3448 | yes | 3 | no | no | no | 0.0313 | 0.0196 | -0.2347 | 0.7555 | `concentrated` | 0.0311 |

## Heat maps (slices through the reference configuration)

Heat map `sig_count` (rows) x `offset` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| sig_count \ offset | 0 | 0.1 | 0.25 |
|---|---|---|---|
| 1 | 0.0977 | 0.1102 | 0.0839 |
| 2 | 0.1363 | 0.1558 | 0.1398 |
| 3 | 0.1694 | 0.1197 | 0.1013 |

Heat map `sig_count` (rows) x `expiry` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| sig_count \ expiry | 5 | 10 | 20 |
|---|---|---|---|
| 1 | 0.1241 | 0.0977 | 0.1678 |
| 2 | 0.1392 | 0.1363 | 0.1241 |
| 3 | 0.1549 | 0.1694 | 0.1580 |

Heat map `offset` (rows) x `expiry` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| offset \ expiry | 5 | 10 | 20 |
|---|---|---|---|
| 0 | 0.1241 | 0.0977 | 0.1678 |
| 0.1 | 0.0904 | 0.1102 | 0.1353 |
| 0.25 | 0.0738 | 0.0839 | 0.1204 |

