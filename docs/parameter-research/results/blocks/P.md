# Block P: evidence tables (RESEARCH — optimistic, survivorship-biased; not product data)

Protocol pr-0.3. Primary objective (pre-registered, §5.2): `exc_12m`. Configurations evaluated in this block: **90**; evaluated in total (all blocks): **755**. No result here is proof of an edge (`00` §12.2) and no value is recommended. Results are optimistic and survivorship-biased (U0 = current S&P 500 + S&P 400 constituents).

Plateau test (§5.3): (a) primary within 20 % of the block best or inside its 95 % bootstrap interval; (b) >= 75 % of grid neighbours also meet (a); (c) same sign in >= 2 of 3 folds. `ins.` = `insufficient sample` (< 30 events/trades), never counted as pass. `nb` = neighbours evaluated. Portfolio blocks R and G have no bootstrap interval, so (a) uses the 20 % band only. A configuration with 0 neighbours is `n/a` for (b).

## Instability and walk-forward (§4.3, §5.4)

Spearman rank correlation of configuration rankings between consecutive folds (flag `unstable` if < 0.3): fold1->fold2: -0.205 (unstable); fold2->fold3: 0.352 (ok)

| fold | validation window | train-best run | train primary | its validation primary | validation rank (share of configs below) | train-best below validation median |
|---|---|---|---|---|---|---|
| 1 | 2006-01-01..2009-12-31 | #52 `P1[hist5]xP2[n6w50]` | 0.0834 | 0.0440 | 0.07 | yes |
| 2 | 2010-01-01..2013-12-31 | #54 `P1[move100]xP2[n6w50]` | 0.0691 | 0.0313 | 0.42 | yes |
| 3 | 2014-01-01..2017-12-31 | #58 `P1[dd50]xP2[n6w50]` | 0.0525 | 0.0351 | 0.47 | yes |

Walk-forward = the list of per-fold validation results of the train-best configuration (not a pooled re-computation).

## Plateau summary

- Block best by primary (dev): #66 `P1[dur24]xP2[n12w20]` = 0.0555
- **Best configuration is flagged `isolated peak`** (fails (b) and/or (c)).
- Configurations meeting all of (a), (b), (c): 79 of 90.

## All configurations (development period 2000-01..2017-12)

| run | label | n | primary (dev) | 95% interval | f1 | f2 | f3 | halfA | halfB | a | nb | (b) | (c) | robust |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| #1 | `P1[ref]xP2[n3w20]` | 5525 | 0.0432 | [0.0372, 0.0499] | 0.0502 | 0.0346 | 0.0428 | 0.0482 | 0.0387 | yes | 10 | yes | yes | yes |
| #2 | `P1[hist5]xP2[n3w20]` | 7977 | 0.0452 | [0.0385, 0.0508] | 0.0440 | 0.0374 | 0.0415 | 0.0451 | 0.0454 | yes | 3 | yes | yes | yes |
| #3 | `P1[move25]xP2[n3w20]` | 5550 | 0.0439 | [0.0381, 0.0505] | 0.0508 | 0.0360 | 0.0425 | 0.0496 | 0.0394 | yes | 3 | yes | yes | yes |
| #4 | `P1[move100]xP2[n3w20]` | 5315 | 0.0435 | [0.0373, 0.0512] | 0.0515 | 0.0346 | 0.0424 | 0.0491 | 0.0389 | yes | 3 | yes | yes | yes |
| #5 | `P1[dur6]xP2[n3w20]` | 5583 | 0.0432 | [0.0373, 0.0508] | 0.0507 | 0.0343 | 0.0424 | 0.0491 | 0.0384 | yes | 3 | yes | yes | yes |
| #6 | `P1[dur24]xP2[n3w20]` | 5284 | 0.0444 | [0.0384, 0.0519] | 0.0528 | 0.0370 | 0.0431 | 0.0500 | 0.0403 | yes | 3 | yes | yes | yes |
| #7 | `P1[dd20]xP2[n3w20]` | 1992 | 0.0317 | [0.0225, 0.0456] | 0.0451 | 0.0263 | 0.0318 | 0.0424 | 0.0101 | yes | 3 | no | yes | no |
| #8 | `P1[dd50]xP2[n3w20]` | 7566 | 0.0447 | [0.0380, 0.0507] | 0.0477 | 0.0369 | 0.0417 | 0.0469 | 0.0428 | yes | 3 | yes | yes | yes |
| #9 | `P1[r2_0.6]xP2[n3w20]` | 5272 | 0.0412 | [0.0343, 0.0478] | 0.0508 | 0.0287 | 0.0421 | 0.0475 | 0.0356 | yes | 4 | yes | yes | yes |
| #10 | `P1[r2_0.8]xP2[n3w20]` | 4281 | 0.0403 | [0.0320, 0.0491] | 0.0502 | 0.0255 | 0.0399 | 0.0471 | 0.0311 | yes | 3 | yes | yes | yes |
| #11 | `P1[ref]xP2[n3w35]` | 7616 | 0.0422 | [0.0358, 0.0500] | 0.0550 | 0.0297 | 0.0306 | 0.0465 | 0.0378 | yes | 11 | yes | yes | yes |
| #12 | `P1[hist5]xP2[n3w35]` | 11357 | 0.0439 | [0.0388, 0.0501] | 0.0405 | 0.0365 | 0.0327 | 0.0427 | 0.0449 | yes | 4 | yes | yes | yes |
| #13 | `P1[move25]xP2[n3w35]` | 7644 | 0.0429 | [0.0364, 0.0504] | 0.0562 | 0.0310 | 0.0308 | 0.0473 | 0.0384 | yes | 4 | yes | yes | yes |
| #14 | `P1[move100]xP2[n3w35]` | 7348 | 0.0430 | [0.0360, 0.0511] | 0.0600 | 0.0284 | 0.0324 | 0.0489 | 0.0372 | yes | 4 | yes | yes | yes |
| #15 | `P1[dur6]xP2[n3w35]` | 7777 | 0.0423 | [0.0352, 0.0498] | 0.0526 | 0.0308 | 0.0302 | 0.0475 | 0.0373 | yes | 4 | yes | yes | yes |
| #16 | `P1[dur24]xP2[n3w35]` | 7169 | 0.0444 | [0.0373, 0.0519] | 0.0603 | 0.0355 | 0.0331 | 0.0498 | 0.0398 | yes | 4 | yes | yes | yes |
| #17 | `P1[dd20]xP2[n3w35]` | 2630 | 0.0272 | [0.0155, 0.0411] | 0.0465 | 0.0159 | 0.0215 | 0.0393 | 0.0073 | no | 4 | yes | yes | no |
| #18 | `P1[dd50]xP2[n3w35]` | 10645 | 0.0449 | [0.0388, 0.0518] | 0.0496 | 0.0359 | 0.0304 | 0.0466 | 0.0433 | yes | 4 | yes | yes | yes |
| #19 | `P1[r2_0.6]xP2[n3w35]` | 7258 | 0.0407 | [0.0328, 0.0486] | 0.0590 | 0.0241 | 0.0315 | 0.0465 | 0.0358 | yes | 5 | yes | yes | yes |
| #20 | `P1[r2_0.8]xP2[n3w35]` | 5932 | 0.0399 | [0.0315, 0.0487] | 0.0548 | 0.0184 | 0.0322 | 0.0479 | 0.0311 | yes | 4 | yes | yes | yes |
| #21 | `P1[ref]xP2[n3w50]` | 8033 | 0.0424 | [0.0328, 0.0507] | 0.0528 | 0.0285 | 0.0275 | 0.0477 | 0.0360 | yes | 10 | yes | yes | yes |
| #22 | `P1[hist5]xP2[n3w50]` | 12109 | 0.0442 | [0.0363, 0.0501] | 0.0360 | 0.0346 | 0.0333 | 0.0422 | 0.0461 | yes | 3 | yes | yes | yes |
| #23 | `P1[move25]xP2[n3w50]` | 8066 | 0.0426 | [0.0337, 0.0508] | 0.0528 | 0.0297 | 0.0276 | 0.0481 | 0.0366 | yes | 3 | yes | yes | yes |
| #24 | `P1[move100]xP2[n3w50]` | 7750 | 0.0428 | [0.0353, 0.0522] | 0.0556 | 0.0276 | 0.0299 | 0.0481 | 0.0378 | yes | 3 | yes | yes | yes |
| #25 | `P1[dur6]xP2[n3w50]` | 8270 | 0.0429 | [0.0354, 0.0506] | 0.0524 | 0.0299 | 0.0276 | 0.0500 | 0.0360 | yes | 3 | yes | yes | yes |
| #26 | `P1[dur24]xP2[n3w50]` | 7516 | 0.0449 | [0.0368, 0.0528] | 0.0599 | 0.0325 | 0.0305 | 0.0512 | 0.0397 | yes | 3 | yes | yes | yes |
| #27 | `P1[dd20]xP2[n3w50]` | 2735 | 0.0290 | [0.0181, 0.0418] | 0.0447 | 0.0160 | 0.0256 | 0.0368 | 0.0139 | no | 3 | no | yes | no |
| #28 | `P1[dd50]xP2[n3w50]` | 11371 | 0.0445 | [0.0381, 0.0524] | 0.0513 | 0.0308 | 0.0292 | 0.0500 | 0.0391 | yes | 3 | yes | yes | yes |
| #29 | `P1[r2_0.6]xP2[n3w50]` | 7633 | 0.0415 | [0.0317, 0.0492] | 0.0536 | 0.0242 | 0.0294 | 0.0481 | 0.0336 | yes | 4 | yes | yes | yes |
| #30 | `P1[r2_0.8]xP2[n3w50]` | 6275 | 0.0412 | [0.0333, 0.0501] | 0.0524 | 0.0207 | 0.0312 | 0.0498 | 0.0310 | yes | 3 | yes | yes | yes |
| #31 | `P1[ref]xP2[n6w20]` | 1532 | 0.0464 | [0.0372, 0.0583] | 0.0726 | 0.0338 | 0.0557 | 0.0530 | 0.0373 | yes | 11 | yes | yes | yes |
| #32 | `P1[hist5]xP2[n6w20]` | 2120 | 0.0494 | [0.0424, 0.0583] | 0.0693 | 0.0391 | 0.0544 | 0.0545 | 0.0435 | yes | 4 | yes | yes | yes |
| #33 | `P1[move25]xP2[n6w20]` | 1540 | 0.0480 | [0.0374, 0.0595] | 0.0741 | 0.0346 | 0.0555 | 0.0555 | 0.0374 | yes | 4 | yes | yes | yes |
| #34 | `P1[move100]xP2[n6w20]` | 1463 | 0.0466 | [0.0363, 0.0571] | 0.0710 | 0.0342 | 0.0557 | 0.0555 | 0.0373 | yes | 4 | yes | yes | yes |
| #35 | `P1[dur6]xP2[n6w20]` | 1539 | 0.0456 | [0.0356, 0.0576] | 0.0710 | 0.0331 | 0.0555 | 0.0529 | 0.0372 | yes | 4 | yes | yes | yes |
| #36 | `P1[dur24]xP2[n6w20]` | 1479 | 0.0465 | [0.0360, 0.0581] | 0.0757 | 0.0321 | 0.0557 | 0.0533 | 0.0374 | yes | 4 | yes | yes | yes |
| #37 | `P1[dd20]xP2[n6w20]` | 611 | 0.0475 | [0.0324, 0.0687] | 0.0767 | 0.0345 | 0.0557 | 0.0528 | 0.0385 | yes | 4 | yes | yes | yes |
| #38 | `P1[dd50]xP2[n6w20]` | 2048 | 0.0468 | [0.0381, 0.0564] | 0.0718 | 0.0339 | 0.0546 | 0.0529 | 0.0385 | yes | 4 | yes | yes | yes |
| #39 | `P1[r2_0.6]xP2[n6w20]` | 1475 | 0.0442 | [0.0341, 0.0569] | 0.0741 | 0.0311 | 0.0555 | 0.0552 | 0.0346 | yes | 5 | yes | yes | yes |
| #40 | `P1[r2_0.8]xP2[n6w20]` | 1198 | 0.0442 | [0.0343, 0.0579] | 0.0710 | 0.0317 | 0.0549 | 0.0568 | 0.0333 | yes | 4 | yes | yes | yes |
| #41 | `P1[ref]xP2[n6w35]` | 3260 | 0.0402 | [0.0310, 0.0492] | 0.0496 | 0.0283 | 0.0305 | 0.0422 | 0.0373 | yes | 12 | yes | yes | yes |
| #42 | `P1[hist5]xP2[n6w35]` | 4714 | 0.0443 | [0.0381, 0.0510] | 0.0495 | 0.0378 | 0.0336 | 0.0420 | 0.0470 | yes | 5 | yes | yes | yes |
| #43 | `P1[move25]xP2[n6w35]` | 3274 | 0.0410 | [0.0319, 0.0495] | 0.0500 | 0.0323 | 0.0315 | 0.0434 | 0.0375 | yes | 5 | yes | yes | yes |
| #44 | `P1[move100]xP2[n6w35]` | 3138 | 0.0415 | [0.0316, 0.0497] | 0.0526 | 0.0294 | 0.0330 | 0.0439 | 0.0379 | yes | 5 | yes | yes | yes |
| #45 | `P1[dur6]xP2[n6w35]` | 3312 | 0.0405 | [0.0289, 0.0479] | 0.0491 | 0.0307 | 0.0296 | 0.0439 | 0.0366 | yes | 5 | yes | yes | yes |
| #46 | `P1[dur24]xP2[n6w35]` | 3109 | 0.0432 | [0.0325, 0.0508] | 0.0533 | 0.0346 | 0.0346 | 0.0470 | 0.0399 | yes | 5 | yes | yes | yes |
| #47 | `P1[dd20]xP2[n6w35]` | 1170 | 0.0312 | [0.0181, 0.0480] | 0.0444 | 0.0186 | 0.0260 | 0.0451 | 0.0109 | yes | 5 | yes | yes | yes |
| #48 | `P1[dd50]xP2[n6w35]` | 4455 | 0.0468 | [0.0393, 0.0533] | 0.0527 | 0.0366 | 0.0334 | 0.0494 | 0.0443 | yes | 5 | yes | yes | yes |
| #49 | `P1[r2_0.6]xP2[n6w35]` | 3129 | 0.0394 | [0.0288, 0.0467] | 0.0497 | 0.0226 | 0.0322 | 0.0422 | 0.0346 | yes | 6 | yes | yes | yes |
| #50 | `P1[r2_0.8]xP2[n6w35]` | 2559 | 0.0399 | [0.0279, 0.0493] | 0.0456 | 0.0220 | 0.0333 | 0.0451 | 0.0316 | yes | 5 | yes | yes | yes |
| #51 | `P1[ref]xP2[n6w50]` | 3859 | 0.0439 | [0.0351, 0.0530] | 0.0495 | 0.0339 | 0.0320 | 0.0507 | 0.0396 | yes | 11 | yes | yes | yes |
| #52 | `P1[hist5]xP2[n6w50]` | 5662 | 0.0466 | [0.0397, 0.0543] | 0.0440 | 0.0384 | 0.0337 | 0.0447 | 0.0489 | yes | 4 | yes | yes | yes |
| #53 | `P1[move25]xP2[n6w50]` | 3873 | 0.0448 | [0.0364, 0.0541] | 0.0498 | 0.0345 | 0.0322 | 0.0516 | 0.0401 | yes | 4 | yes | yes | yes |
| #54 | `P1[move100]xP2[n6w50]` | 3726 | 0.0452 | [0.0358, 0.0542] | 0.0519 | 0.0313 | 0.0351 | 0.0520 | 0.0391 | yes | 4 | yes | yes | yes |
| #55 | `P1[dur6]xP2[n6w50]` | 3937 | 0.0446 | [0.0362, 0.0531] | 0.0494 | 0.0343 | 0.0344 | 0.0512 | 0.0388 | yes | 4 | yes | yes | yes |
| #56 | `P1[dur24]xP2[n6w50]` | 3619 | 0.0453 | [0.0347, 0.0546] | 0.0525 | 0.0341 | 0.0314 | 0.0545 | 0.0370 | yes | 4 | yes | yes | yes |
| #57 | `P1[dd20]xP2[n6w50]` | 1344 | 0.0317 | [0.0161, 0.0469] | 0.0423 | 0.0232 | 0.0267 | 0.0417 | 0.0183 | yes | 4 | yes | yes | yes |
| #58 | `P1[dd50]xP2[n6w50]` | 5363 | 0.0478 | [0.0405, 0.0541] | 0.0513 | 0.0363 | 0.0351 | 0.0525 | 0.0442 | yes | 4 | yes | yes | yes |
| #59 | `P1[r2_0.6]xP2[n6w50]` | 3681 | 0.0415 | [0.0316, 0.0499] | 0.0501 | 0.0262 | 0.0320 | 0.0490 | 0.0362 | yes | 5 | yes | yes | yes |
| #60 | `P1[r2_0.8]xP2[n6w50]` | 3032 | 0.0410 | [0.0297, 0.0518] | 0.0444 | 0.0220 | 0.0304 | 0.0500 | 0.0329 | yes | 4 | yes | yes | yes |
| #61 | `P1[ref]xP2[n12w20]` | 184 | 0.0537 | [0.0306, 0.0816] | ins. | 0.0305 | 0.0820 | 0.0320 | 0.0653 | yes | 10 | yes | no | no |
| #62 | `P1[hist5]xP2[n12w20]` | 220 | 0.0506 | [0.0285, 0.0724] | 0.0494 | 0.0218 | 0.0820 | 0.0516 | 0.0464 | yes | 3 | yes | yes | yes |
| #63 | `P1[move25]xP2[n12w20]` | 186 | 0.0537 | [0.0301, 0.0816] | ins. | 0.0305 | 0.0820 | 0.0320 | 0.0653 | yes | 3 | yes | no | no |
| #64 | `P1[move100]xP2[n12w20]` | 172 | 0.0551 | [0.0305, 0.0799] | ins. | 0.0305 | 0.0820 | 0.0321 | 0.0653 | yes | 3 | yes | no | no |
| #65 | `P1[dur6]xP2[n12w20]` | 186 | 0.0537 | [0.0309, 0.0816] | ins. | 0.0305 | 0.0818 | 0.0315 | 0.0653 | yes | 3 | yes | no | no |
| #66 | `P1[dur24]xP2[n12w20]` | 182 | 0.0555 | [0.0305, 0.0810] | ins. | 0.0305 | 0.0903 | 0.0315 | 0.0653 | yes | 3 | yes | no | no (isolated peak) |
| #67 | `P1[dd20]xP2[n12w20]` | 79 | 0.0291 | [-0.0189, 0.0538] | ins. | ins. | ins. | 0.0320 | ins. | no | 3 | yes | no | no |
| #68 | `P1[dd50]xP2[n12w20]` | 225 | 0.0480 | [0.0295, 0.0718] | 0.0551 | 0.0235 | 0.0913 | 0.0381 | 0.0551 | yes | 3 | yes | yes | yes |
| #69 | `P1[r2_0.6]xP2[n12w20]` | 176 | 0.0464 | [0.0256, 0.0731] | ins. | 0.0235 | 0.0800 | 0.0320 | 0.0541 | yes | 4 | yes | no | no |
| #70 | `P1[r2_0.8]xP2[n12w20]` | 130 | 0.0408 | [0.0050, 0.0771] | ins. | -0.0032 | ins. | 0.0321 | 0.0415 | yes | 3 | yes | no | no |
| #71 | `P1[ref]xP2[n12w35]` | 906 | 0.0408 | [0.0296, 0.0558] | 0.0456 | 0.0391 | 0.0394 | 0.0392 | 0.0451 | yes | 11 | yes | yes | yes |
| #72 | `P1[hist5]xP2[n12w35]` | 1246 | 0.0428 | [0.0337, 0.0554] | 0.0552 | 0.0377 | 0.0407 | 0.0371 | 0.0509 | yes | 4 | yes | yes | yes |
| #73 | `P1[move25]xP2[n12w35]` | 909 | 0.0412 | [0.0283, 0.0533] | 0.0485 | 0.0394 | 0.0392 | 0.0392 | 0.0456 | yes | 4 | yes | yes | yes |
| #74 | `P1[move100]xP2[n12w35]` | 883 | 0.0416 | [0.0301, 0.0551] | 0.0588 | 0.0382 | 0.0394 | 0.0404 | 0.0437 | yes | 4 | yes | yes | yes |
| #75 | `P1[dur6]xP2[n12w35]` | 916 | 0.0412 | [0.0291, 0.0543] | 0.0456 | 0.0384 | 0.0394 | 0.0404 | 0.0428 | yes | 4 | yes | yes | yes |
| #76 | `P1[dur24]xP2[n12w35]` | 884 | 0.0456 | [0.0307, 0.0601] | 0.0565 | 0.0397 | 0.0461 | 0.0469 | 0.0437 | yes | 4 | yes | yes | yes |
| #77 | `P1[dd20]xP2[n12w35]` | 360 | 0.0510 | [0.0241, 0.0699] | 0.0608 | 0.0378 | 0.0568 | 0.0542 | 0.0385 | yes | 4 | yes | yes | yes |
| #78 | `P1[dd50]xP2[n12w35]` | 1192 | 0.0457 | [0.0354, 0.0605] | 0.0398 | 0.0391 | 0.0478 | 0.0427 | 0.0463 | yes | 4 | yes | yes | yes |
| #79 | `P1[r2_0.6]xP2[n12w35]` | 866 | 0.0396 | [0.0245, 0.0517] | 0.0455 | 0.0386 | 0.0392 | 0.0397 | 0.0388 | yes | 5 | yes | yes | yes |
| #80 | `P1[r2_0.8]xP2[n12w35]` | 719 | 0.0526 | [0.0391, 0.0672] | 0.0485 | 0.0485 | 0.0658 | 0.0558 | 0.0478 | yes | 4 | yes | yes | yes |
| #81 | `P1[ref]xP2[n12w50]` | 1478 | 0.0466 | [0.0346, 0.0560] | 0.0472 | 0.0443 | 0.0426 | 0.0502 | 0.0434 | yes | 10 | yes | yes | yes |
| #82 | `P1[hist5]xP2[n12w50]` | 2138 | 0.0463 | [0.0387, 0.0557] | 0.0501 | 0.0448 | 0.0322 | 0.0498 | 0.0443 | yes | 3 | yes | yes | yes |
| #83 | `P1[move25]xP2[n12w50]` | 1487 | 0.0464 | [0.0343, 0.0557] | 0.0452 | 0.0450 | 0.0390 | 0.0501 | 0.0434 | yes | 3 | yes | yes | yes |
| #84 | `P1[move100]xP2[n12w50]` | 1424 | 0.0497 | [0.0394, 0.0572] | 0.0504 | 0.0436 | 0.0479 | 0.0516 | 0.0456 | yes | 3 | yes | yes | yes |
| #85 | `P1[dur6]xP2[n12w50]` | 1500 | 0.0453 | [0.0324, 0.0553] | 0.0452 | 0.0426 | 0.0390 | 0.0502 | 0.0425 | yes | 3 | yes | yes | yes |
| #86 | `P1[dur24]xP2[n12w50]` | 1427 | 0.0466 | [0.0318, 0.0562] | 0.0495 | 0.0419 | 0.0390 | 0.0515 | 0.0424 | yes | 3 | yes | yes | yes |
| #87 | `P1[dd20]xP2[n12w50]` | 547 | 0.0463 | [0.0236, 0.0606] | 0.0289 | 0.0432 | 0.0420 | 0.0515 | 0.0422 | yes | 3 | yes | yes | yes |
| #88 | `P1[dd50]xP2[n12w50]` | 1970 | 0.0448 | [0.0355, 0.0517] | 0.0441 | 0.0414 | 0.0328 | 0.0457 | 0.0434 | yes | 3 | yes | yes | yes |
| #89 | `P1[r2_0.6]xP2[n12w50]` | 1412 | 0.0451 | [0.0337, 0.0546] | 0.0427 | 0.0419 | 0.0434 | 0.0500 | 0.0425 | yes | 4 | yes | yes | yes |
| #90 | `P1[r2_0.8]xP2[n12w50]` | 1170 | 0.0494 | [0.0333, 0.0571] | 0.0452 | 0.0426 | 0.0540 | 0.0515 | 0.0425 | yes | 3 | yes | yes | yes |

## Heat maps (slices through the reference configuration)

Heat map `hist_years` (rows) x `p1_move` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| hist_years \ p1_move | 25 | 50 | 100 |
|---|---|---|---|
| 5 | - | 0.0443 | - |
| 10 | 0.0410 | 0.0402 | 0.0415 |

Heat map `hist_years` (rows) x `p1_dur` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| hist_years \ p1_dur | 6 | 12 | 24 |
|---|---|---|---|
| 5 | - | 0.0443 | - |
| 10 | 0.0405 | 0.0402 | 0.0432 |

Heat map `hist_years` (rows) x `p1_dd` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| hist_years \ p1_dd | 20 | 35 | 50 |
|---|---|---|---|
| 5 | - | 0.0443 | - |
| 10 | 0.0312 | 0.0402 | 0.0468 |

Heat map `hist_years` (rows) x `p1_r2` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| hist_years \ p1_r2 | off | 0.6 | 0.8 |
|---|---|---|---|
| 5 | 0.0443 | - | - |
| 10 | 0.0402 | 0.0394 | 0.0399 |

Heat map `hist_years` (rows) x `base_n` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| hist_years \ base_n | 3 | 6 | 12 |
|---|---|---|---|
| 5 | 0.0439 | 0.0443 | 0.0428 |
| 10 | 0.0422 | 0.0402 | 0.0408 |

Heat map `hist_years` (rows) x `base_width` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| hist_years \ base_width | 20 | 35 | 50 |
|---|---|---|---|
| 5 | 0.0494 | 0.0443 | 0.0466 |
| 10 | 0.0464 | 0.0402 | 0.0439 |

Heat map `p1_move` (rows) x `p1_dur` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| p1_move \ p1_dur | 6 | 12 | 24 |
|---|---|---|---|
| 25 | - | 0.0410 | - |
| 50 | 0.0405 | 0.0402 | 0.0432 |
| 100 | - | 0.0415 | - |

Heat map `p1_move` (rows) x `p1_dd` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| p1_move \ p1_dd | 20 | 35 | 50 |
|---|---|---|---|
| 25 | - | 0.0410 | - |
| 50 | 0.0312 | 0.0402 | 0.0468 |
| 100 | - | 0.0415 | - |

Heat map `p1_move` (rows) x `p1_r2` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| p1_move \ p1_r2 | off | 0.6 | 0.8 |
|---|---|---|---|
| 25 | 0.0410 | - | - |
| 50 | 0.0402 | 0.0394 | 0.0399 |
| 100 | 0.0415 | - | - |

Heat map `p1_move` (rows) x `base_n` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| p1_move \ base_n | 3 | 6 | 12 |
|---|---|---|---|
| 25 | 0.0429 | 0.0410 | 0.0412 |
| 50 | 0.0422 | 0.0402 | 0.0408 |
| 100 | 0.0430 | 0.0415 | 0.0416 |

Heat map `p1_move` (rows) x `base_width` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| p1_move \ base_width | 20 | 35 | 50 |
|---|---|---|---|
| 25 | 0.0480 | 0.0410 | 0.0448 |
| 50 | 0.0464 | 0.0402 | 0.0439 |
| 100 | 0.0466 | 0.0415 | 0.0452 |

Heat map `p1_dur` (rows) x `p1_dd` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| p1_dur \ p1_dd | 20 | 35 | 50 |
|---|---|---|---|
| 6 | - | 0.0405 | - |
| 12 | 0.0312 | 0.0402 | 0.0468 |
| 24 | - | 0.0432 | - |

Heat map `p1_dur` (rows) x `p1_r2` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| p1_dur \ p1_r2 | off | 0.6 | 0.8 |
|---|---|---|---|
| 6 | 0.0405 | - | - |
| 12 | 0.0402 | 0.0394 | 0.0399 |
| 24 | 0.0432 | - | - |

Heat map `p1_dur` (rows) x `base_n` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| p1_dur \ base_n | 3 | 6 | 12 |
|---|---|---|---|
| 6 | 0.0423 | 0.0405 | 0.0412 |
| 12 | 0.0422 | 0.0402 | 0.0408 |
| 24 | 0.0444 | 0.0432 | 0.0456 |

Heat map `p1_dur` (rows) x `base_width` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| p1_dur \ base_width | 20 | 35 | 50 |
|---|---|---|---|
| 6 | 0.0456 | 0.0405 | 0.0446 |
| 12 | 0.0464 | 0.0402 | 0.0439 |
| 24 | 0.0465 | 0.0432 | 0.0453 |

Heat map `p1_dd` (rows) x `p1_r2` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| p1_dd \ p1_r2 | off | 0.6 | 0.8 |
|---|---|---|---|
| 20 | 0.0312 | - | - |
| 35 | 0.0402 | 0.0394 | 0.0399 |
| 50 | 0.0468 | - | - |

Heat map `p1_dd` (rows) x `base_n` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| p1_dd \ base_n | 3 | 6 | 12 |
|---|---|---|---|
| 20 | 0.0272 | 0.0312 | 0.0510 |
| 35 | 0.0422 | 0.0402 | 0.0408 |
| 50 | 0.0449 | 0.0468 | 0.0457 |

Heat map `p1_dd` (rows) x `base_width` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| p1_dd \ base_width | 20 | 35 | 50 |
|---|---|---|---|
| 20 | 0.0475 | 0.0312 | 0.0317 |
| 35 | 0.0464 | 0.0402 | 0.0439 |
| 50 | 0.0468 | 0.0468 | 0.0478 |

Heat map `p1_r2` (rows) x `base_n` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| p1_r2 \ base_n | 3 | 6 | 12 |
|---|---|---|---|
| off | 0.0422 | 0.0402 | 0.0408 |
| 0.6 | 0.0407 | 0.0394 | 0.0396 |
| 0.8 | 0.0399 | 0.0399 | 0.0526 |

Heat map `p1_r2` (rows) x `base_width` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| p1_r2 \ base_width | 20 | 35 | 50 |
|---|---|---|---|
| off | 0.0464 | 0.0402 | 0.0439 |
| 0.6 | 0.0442 | 0.0394 | 0.0415 |
| 0.8 | 0.0442 | 0.0399 | 0.0410 |

Heat map `base_n` (rows) x `base_width` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| base_n \ base_width | 20 | 35 | 50 |
|---|---|---|---|
| 3 | 0.0432 | 0.0422 | 0.0424 |
| 6 | 0.0464 | 0.0402 | 0.0439 |
| 12 | 0.0537 | 0.0408 | 0.0466 |

