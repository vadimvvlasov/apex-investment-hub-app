# Block B: evidence tables (RESEARCH — optimistic, survivorship-biased; not product data)

Protocol pr-0.3. Primary objective (pre-registered, §5.2): `exc_12m`. Configurations evaluated in this block: **126**; evaluated in total (all blocks): **755**. No result here is proof of an edge (`00` §12.2) and no value is recommended. Results are optimistic and survivorship-biased (U0 = current S&P 500 + S&P 400 constituents).

Plateau test (§5.3): (a) primary within 20 % of the block best or inside its 95 % bootstrap interval; (b) >= 75 % of grid neighbours also meet (a); (c) same sign in >= 2 of 3 folds. `ins.` = `insufficient sample` (< 30 events/trades), never counted as pass. `nb` = neighbours evaluated. Portfolio blocks R and G have no bootstrap interval, so (a) uses the 20 % band only. A configuration with 0 neighbours is `n/a` for (b).

## Instability and walk-forward (§4.3, §5.4)

Spearman rank correlation of configuration rankings between consecutive folds (flag `unstable` if < 0.3): fold1->fold2: -0.170 (unstable); fold2->fold3: 0.071 (unstable)

| fold | validation window | train-best run | train primary | its validation primary | validation rank (share of configs below) | train-best below validation median |
|---|---|---|---|---|---|---|
| 1 | 2006-01-01..2009-12-31 | #131 `close/buf1.0/cl3/str0.75` | 0.1117 | -0.0094 | 0.00 | yes |
| 2 | 2010-01-01..2013-12-31 | #128 `close/buf1.0/cl3/vol1.5` | 0.0937 | ins. | ins. | yes |
| 3 | 2014-01-01..2017-12-31 | #143 `close/buf3.0/cl2/ath` | 0.0650 | 0.0078 | 0.29 | yes |

Walk-forward = the list of per-fold validation results of the train-best configuration (not a pooled re-computation).

## Plateau summary

- Block best by primary (dev): #135 `close/buf3.0/cl1/vol1.5` = 0.0494
- **Best configuration is flagged `isolated peak`** (fails (b) and/or (c)).
- Configurations meeting all of (a), (b), (c): 114 of 126.

## All configurations (development period 2000-01..2017-12)

| run | label | n | primary (dev) | 95% interval | f1 | f2 | f3 | halfA | halfB | a | nb | (b) | (c) | robust |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| #91 | `close/buf0.0/cl1/ref` | 2249 | 0.0338 | [0.0225, 0.0428] | 0.0598 | 0.0277 | 0.0151 | 0.0365 | 0.0285 | yes | 4 | yes | yes | yes |
| #92 | `close/buf0.0/cl1/vol1.0` | 1431 | 0.0403 | [0.0269, 0.0510] | 0.0593 | 0.0422 | 0.0110 | 0.0393 | 0.0424 | yes | 4 | yes | yes | yes |
| #93 | `close/buf0.0/cl1/vol1.5` | 220 | 0.0262 | [0.0017, 0.0509] | 0.0404 | -0.0012 | 0.0220 | 0.0126 | 0.0395 | yes | 3 | no | yes | no |
| #94 | `close/buf0.0/cl1/ath` | 1209 | 0.0304 | [0.0172, 0.0437] | 0.0870 | 0.0285 | 0.0101 | 0.0348 | 0.0281 | yes | 2 | yes | yes | yes |
| #95 | `close/buf0.0/cl1/str0.5` | 2195 | 0.0325 | [0.0219, 0.0420] | 0.0569 | 0.0285 | 0.0126 | 0.0364 | 0.0281 | yes | 4 | yes | yes | yes |
| #96 | `close/buf0.0/cl1/str0.75` | 1909 | 0.0312 | [0.0188, 0.0398] | 0.0593 | 0.0255 | 0.0102 | 0.0361 | 0.0213 | yes | 3 | yes | yes | yes |
| #97 | `close/buf0.0/cl1/invmid` | 2249 | 0.0338 | [0.0225, 0.0428] | 0.0598 | 0.0277 | 0.0151 | 0.0365 | 0.0285 | yes | 2 | yes | yes | yes |
| #98 | `close/buf0.0/cl2/ref` | 1840 | 0.0352 | [0.0272, 0.0438] | 0.0625 | 0.0350 | 0.0186 | 0.0366 | 0.0345 | yes | 5 | yes | yes | yes |
| #99 | `close/buf0.0/cl2/vol1.0` | 1007 | 0.0315 | [0.0163, 0.0454] | 0.0409 | 0.0410 | 0.0041 | 0.0253 | 0.0400 | yes | 5 | yes | yes | yes |
| #100 | `close/buf0.0/cl2/vol1.5` | 133 | -0.0024 | [-0.0402, 0.0637] | 0.0574 | -0.0024 | ins. | -0.0427 | 0.0595 | no | 4 | yes | no | no |
| #101 | `close/buf0.0/cl2/ath` | 1005 | 0.0369 | [0.0240, 0.0471] | 0.0893 | 0.0379 | 0.0194 | 0.0468 | 0.0281 | yes | 3 | yes | yes | yes |
| #102 | `close/buf0.0/cl2/str0.5` | 1496 | 0.0324 | [0.0234, 0.0416] | 0.0638 | 0.0353 | 0.0114 | 0.0317 | 0.0337 | yes | 5 | yes | yes | yes |
| #103 | `close/buf0.0/cl2/str0.75` | 1022 | 0.0307 | [0.0163, 0.0422] | 0.0509 | 0.0290 | 0.0034 | 0.0265 | 0.0341 | yes | 4 | yes | yes | yes |
| #104 | `close/buf0.0/cl2/invmid` | 1840 | 0.0352 | [0.0272, 0.0438] | 0.0625 | 0.0350 | 0.0186 | 0.0366 | 0.0345 | yes | 3 | yes | yes | yes |
| #105 | `close/buf0.0/cl3/ref` | 1618 | 0.0320 | [0.0213, 0.0418] | 0.0420 | 0.0379 | 0.0047 | 0.0371 | 0.0243 | yes | 4 | yes | yes | yes |
| #106 | `close/buf0.0/cl3/vol1.0` | 876 | 0.0314 | [0.0133, 0.0478] | 0.0190 | 0.0360 | 0.0065 | 0.0345 | 0.0246 | yes | 4 | yes | yes | yes |
| #107 | `close/buf0.0/cl3/vol1.5` | 123 | 0.0260 | [-0.0049, 0.0600] | 0.0175 | 0.0111 | ins. | 0.0158 | 0.0267 | yes | 3 | no | no | no |
| #108 | `close/buf0.0/cl3/ath` | 824 | 0.0254 | [0.0146, 0.0409] | 0.0378 | 0.0360 | 0.0108 | 0.0429 | 0.0135 | yes | 2 | yes | yes | yes |
| #109 | `close/buf0.0/cl3/str0.5` | 1235 | 0.0289 | [0.0152, 0.0403] | 0.0246 | 0.0379 | -0.0004 | 0.0360 | 0.0190 | yes | 4 | yes | yes | yes |
| #110 | `close/buf0.0/cl3/str0.75` | 836 | 0.0286 | [0.0125, 0.0425] | 0.0190 | 0.0404 | -0.0159 | 0.0287 | 0.0257 | yes | 3 | yes | yes | yes |
| #111 | `close/buf0.0/cl3/invmid` | 1618 | 0.0320 | [0.0213, 0.0418] | 0.0420 | 0.0379 | 0.0047 | 0.0371 | 0.0243 | yes | 2 | yes | yes | yes |
| #112 | `close/buf1.0/cl1/ref` | 2023 | 0.0364 | [0.0241, 0.0471] | 0.0625 | 0.0304 | 0.0167 | 0.0426 | 0.0270 | yes | 5 | yes | yes | yes |
| #113 | `close/buf1.0/cl1/vol1.0` | 1267 | 0.0400 | [0.0259, 0.0518] | 0.0611 | 0.0436 | 0.0026 | 0.0424 | 0.0365 | yes | 5 | yes | yes | yes |
| #114 | `close/buf1.0/cl1/vol1.5` | 194 | 0.0304 | [0.0001, 0.0580] | 0.0404 | -0.0010 | 0.0220 | 0.0131 | 0.0506 | yes | 4 | yes | yes | yes |
| #115 | `close/buf1.0/cl1/ath` | 1097 | 0.0308 | [0.0182, 0.0466] | 0.0886 | 0.0287 | 0.0105 | 0.0428 | 0.0206 | yes | 3 | yes | yes | yes |
| #116 | `close/buf1.0/cl1/str0.5` | 1987 | 0.0359 | [0.0221, 0.0464] | 0.0616 | 0.0302 | 0.0121 | 0.0420 | 0.0262 | yes | 5 | yes | yes | yes |
| #117 | `close/buf1.0/cl1/str0.75` | 1732 | 0.0344 | [0.0199, 0.0463] | 0.0611 | 0.0300 | 0.0099 | 0.0404 | 0.0218 | yes | 4 | yes | yes | yes |
| #118 | `close/buf1.0/cl1/invmid` | 2023 | 0.0364 | [0.0241, 0.0471] | 0.0625 | 0.0304 | 0.0167 | 0.0426 | 0.0270 | yes | 3 | yes | yes | yes |
| #119 | `close/buf1.0/cl2/ref` | 1640 | 0.0322 | [0.0227, 0.0421] | 0.0638 | 0.0340 | 0.0031 | 0.0365 | 0.0299 | yes | 6 | yes | yes | yes |
| #120 | `close/buf1.0/cl2/vol1.0` | 865 | 0.0308 | [0.0174, 0.0440] | 0.0398 | 0.0304 | 0.0056 | 0.0237 | 0.0398 | yes | 6 | yes | yes | yes |
| #121 | `close/buf1.0/cl2/vol1.5` | 110 | 0.0228 | [-0.0427, 0.0638] | ins. | ins. | ins. | -0.0145 | 0.0550 | yes | 5 | yes | no | no |
| #122 | `close/buf1.0/cl2/ath` | 904 | 0.0312 | [0.0194, 0.0441] | 0.0754 | 0.0315 | 0.0105 | 0.0419 | 0.0190 | yes | 4 | yes | yes | yes |
| #123 | `close/buf1.0/cl2/str0.5` | 1309 | 0.0309 | [0.0211, 0.0395] | 0.0464 | 0.0334 | 0.0046 | 0.0315 | 0.0299 | yes | 6 | yes | yes | yes |
| #124 | `close/buf1.0/cl2/str0.75` | 852 | 0.0275 | [0.0089, 0.0351] | 0.0307 | 0.0245 | 0.0011 | 0.0253 | 0.0299 | yes | 5 | yes | yes | yes |
| #125 | `close/buf1.0/cl2/invmid` | 1640 | 0.0322 | [0.0227, 0.0421] | 0.0638 | 0.0340 | 0.0031 | 0.0365 | 0.0299 | yes | 4 | yes | yes | yes |
| #126 | `close/buf1.0/cl3/ref` | 1399 | 0.0350 | [0.0245, 0.0429] | 0.0512 | 0.0401 | 0.0105 | 0.0417 | 0.0231 | yes | 5 | yes | yes | yes |
| #127 | `close/buf1.0/cl3/vol1.0` | 713 | 0.0345 | [0.0201, 0.0490] | 0.0278 | 0.0379 | 0.0153 | 0.0422 | 0.0241 | yes | 5 | yes | yes | yes |
| #128 | `close/buf1.0/cl3/vol1.5` | 98 | 0.0491 | [-0.0206, 0.0937] | ins. | ins. | ins. | 0.0358 | 0.0501 | yes | 4 | yes | no | no |
| #129 | `close/buf1.0/cl3/ath` | 724 | 0.0277 | [0.0151, 0.0421] | 0.0399 | 0.0400 | 0.0129 | 0.0490 | 0.0088 | yes | 3 | yes | yes | yes |
| #130 | `close/buf1.0/cl3/str0.5` | 1054 | 0.0311 | [0.0177, 0.0428] | 0.0203 | 0.0398 | 0.0085 | 0.0399 | 0.0174 | yes | 5 | yes | yes | yes |
| #131 | `close/buf1.0/cl3/str0.75` | 666 | 0.0321 | [0.0140, 0.0474] | -0.0094 | 0.0405 | -0.0140 | 0.0345 | 0.0276 | yes | 4 | yes | no | no |
| #132 | `close/buf1.0/cl3/invmid` | 1399 | 0.0350 | [0.0245, 0.0429] | 0.0512 | 0.0401 | 0.0105 | 0.0417 | 0.0231 | yes | 3 | yes | yes | yes |
| #133 | `close/buf3.0/cl1/ref` | 1468 | 0.0349 | [0.0181, 0.0495] | 0.0659 | 0.0310 | 0.0018 | 0.0411 | 0.0240 | yes | 4 | yes | yes | yes |
| #134 | `close/buf3.0/cl1/vol1.0` | 911 | 0.0417 | [0.0184, 0.0540] | 0.0650 | 0.0400 | -0.0024 | 0.0457 | 0.0341 | yes | 4 | yes | yes | yes |
| #135 | `close/buf3.0/cl1/vol1.5` | 142 | 0.0494 | [0.0120, 0.0697] | ins. | 0.0033 | 0.0341 | 0.0263 | 0.0627 | yes | 3 | yes | no | no (isolated peak) |
| #136 | `close/buf3.0/cl1/ath` | 796 | 0.0212 | [0.0091, 0.0420] | 0.0691 | 0.0301 | -0.0006 | 0.0361 | 0.0150 | yes | 2 | yes | yes | yes |
| #137 | `close/buf3.0/cl1/str0.5` | 1460 | 0.0341 | [0.0181, 0.0486] | 0.0659 | 0.0297 | 0.0020 | 0.0409 | 0.0230 | yes | 4 | yes | yes | yes |
| #138 | `close/buf3.0/cl1/str0.75` | 1301 | 0.0277 | [0.0088, 0.0411] | 0.0659 | 0.0210 | -0.0015 | 0.0347 | 0.0174 | yes | 3 | yes | yes | yes |
| #139 | `close/buf3.0/cl1/invmid` | 1468 | 0.0349 | [0.0181, 0.0495] | 0.0659 | 0.0310 | 0.0018 | 0.0411 | 0.0240 | yes | 2 | yes | yes | yes |
| #140 | `close/buf3.0/cl2/ref` | 1158 | 0.0310 | [0.0232, 0.0417] | 0.0585 | 0.0307 | 0.0059 | 0.0366 | 0.0289 | yes | 5 | yes | yes | yes |
| #141 | `close/buf3.0/cl2/vol1.0` | 561 | 0.0299 | [0.0110, 0.0449] | 0.0422 | 0.0267 | -0.0250 | 0.0206 | 0.0401 | yes | 5 | yes | yes | yes |
| #142 | `close/buf3.0/cl2/vol1.5` | 77 | 0.0404 | [-0.0299, 0.1021] | ins. | ins. | ins. | 0.0620 | 0.0336 | yes | 4 | yes | no | no |
| #143 | `close/buf3.0/cl2/ath` | 629 | 0.0369 | [0.0235, 0.0567] | 0.1065 | 0.0384 | 0.0078 | 0.0563 | 0.0183 | yes | 3 | yes | yes | yes |
| #144 | `close/buf3.0/cl2/str0.5` | 912 | 0.0299 | [0.0190, 0.0409] | 0.0392 | 0.0296 | 0.0148 | 0.0312 | 0.0296 | yes | 5 | yes | yes | yes |
| #145 | `close/buf3.0/cl2/str0.75` | 563 | 0.0272 | [0.0130, 0.0398] | 0.0243 | 0.0260 | 0.0011 | 0.0257 | 0.0280 | yes | 4 | yes | yes | yes |
| #146 | `close/buf3.0/cl2/invmid` | 1158 | 0.0310 | [0.0232, 0.0417] | 0.0585 | 0.0307 | 0.0059 | 0.0366 | 0.0289 | yes | 3 | yes | yes | yes |
| #147 | `close/buf3.0/cl3/ref` | 954 | 0.0404 | [0.0266, 0.0518] | 0.0648 | 0.0392 | 0.0142 | 0.0428 | 0.0290 | yes | 4 | yes | yes | yes |
| #148 | `close/buf3.0/cl3/vol1.0` | 428 | 0.0345 | [0.0152, 0.0593] | 0.0162 | 0.0379 | 0.0050 | 0.0489 | 0.0241 | yes | 4 | yes | yes | yes |
| #149 | `close/buf3.0/cl3/vol1.5` | 49 | 0.0260 | [-0.0206, 0.1075] | ins. | ins. | ins. | ins. | ins. | yes | 3 | yes | no | no |
| #150 | `close/buf3.0/cl3/ath` | 471 | 0.0405 | [0.0244, 0.0537] | 0.0659 | 0.0399 | 0.0266 | 0.0603 | 0.0129 | yes | 2 | yes | yes | yes |
| #151 | `close/buf3.0/cl3/str0.5` | 691 | 0.0329 | [0.0157, 0.0428] | 0.0161 | 0.0388 | 0.0070 | 0.0377 | 0.0203 | yes | 4 | yes | yes | yes |
| #152 | `close/buf3.0/cl3/str0.75` | 418 | 0.0331 | [0.0070, 0.0471] | -0.0073 | 0.0392 | -0.0147 | 0.0392 | 0.0177 | yes | 3 | yes | no | no |
| #153 | `close/buf3.0/cl3/invmid` | 954 | 0.0404 | [0.0266, 0.0518] | 0.0648 | 0.0392 | 0.0142 | 0.0428 | 0.0290 | yes | 2 | yes | yes | yes |
| #154 | `high/buf0.0/cl1/ref` | 2859 | 0.0385 | [0.0317, 0.0500] | 0.0611 | 0.0311 | 0.0294 | 0.0471 | 0.0279 | yes | 4 | yes | yes | yes |
| #155 | `high/buf0.0/cl1/vol1.0` | 1933 | 0.0437 | [0.0320, 0.0551] | 0.0550 | 0.0400 | 0.0227 | 0.0440 | 0.0431 | yes | 4 | yes | yes | yes |
| #156 | `high/buf0.0/cl1/vol1.5` | 343 | 0.0320 | [0.0153, 0.0509] | 0.0414 | 0.0127 | 0.0278 | 0.0206 | 0.0378 | yes | 3 | yes | yes | yes |
| #157 | `high/buf0.0/cl1/ath` | 1470 | 0.0384 | [0.0284, 0.0496] | 0.0806 | 0.0325 | 0.0258 | 0.0420 | 0.0357 | yes | 2 | yes | yes | yes |
| #158 | `high/buf0.0/cl1/str0.5` | 2527 | 0.0367 | [0.0278, 0.0452] | 0.0583 | 0.0296 | 0.0282 | 0.0422 | 0.0283 | yes | 4 | yes | yes | yes |
| #159 | `high/buf0.0/cl1/str0.75` | 2084 | 0.0331 | [0.0220, 0.0430] | 0.0571 | 0.0277 | 0.0200 | 0.0399 | 0.0222 | yes | 3 | yes | yes | yes |
| #160 | `high/buf0.0/cl1/invmid` | 2859 | 0.0385 | [0.0317, 0.0500] | 0.0611 | 0.0311 | 0.0294 | 0.0471 | 0.0279 | yes | 2 | yes | yes | yes |
| #161 | `high/buf0.0/cl2/ref` | 2523 | 0.0394 | [0.0311, 0.0515] | 0.0491 | 0.0468 | 0.0228 | 0.0456 | 0.0352 | yes | 5 | yes | yes | yes |
| #162 | `high/buf0.0/cl2/vol1.0` | 1605 | 0.0376 | [0.0285, 0.0520] | 0.0463 | 0.0377 | 0.0247 | 0.0339 | 0.0417 | yes | 5 | yes | yes | yes |
| #163 | `high/buf0.0/cl2/vol1.5` | 286 | 0.0270 | [0.0021, 0.0525] | 0.0414 | 0.0262 | -0.0008 | 0.0047 | 0.0471 | yes | 4 | yes | yes | yes |
| #164 | `high/buf0.0/cl2/ath` | 1256 | 0.0385 | [0.0261, 0.0540] | 0.0661 | 0.0373 | 0.0208 | 0.0407 | 0.0364 | yes | 3 | yes | yes | yes |
| #165 | `high/buf0.0/cl2/str0.5` | 1990 | 0.0399 | [0.0308, 0.0515] | 0.0509 | 0.0488 | 0.0206 | 0.0423 | 0.0385 | yes | 5 | yes | yes | yes |
| #166 | `high/buf0.0/cl2/str0.75` | 1470 | 0.0404 | [0.0280, 0.0498] | 0.0481 | 0.0438 | 0.0101 | 0.0390 | 0.0424 | yes | 4 | yes | yes | yes |
| #167 | `high/buf0.0/cl2/invmid` | 2523 | 0.0394 | [0.0311, 0.0515] | 0.0491 | 0.0468 | 0.0228 | 0.0456 | 0.0352 | yes | 3 | yes | yes | yes |
| #168 | `high/buf0.0/cl3/ref` | 2248 | 0.0417 | [0.0329, 0.0503] | 0.0503 | 0.0415 | 0.0223 | 0.0430 | 0.0403 | yes | 4 | yes | yes | yes |
| #169 | `high/buf0.0/cl3/vol1.0` | 1432 | 0.0416 | [0.0299, 0.0536] | 0.0159 | 0.0470 | 0.0301 | 0.0468 | 0.0398 | yes | 4 | yes | yes | yes |
| #170 | `high/buf0.0/cl3/vol1.5` | 243 | 0.0337 | [0.0063, 0.0621] | 0.0175 | 0.0302 | 0.0105 | 0.0062 | 0.0559 | yes | 3 | yes | yes | yes |
| #171 | `high/buf0.0/cl3/ath` | 1087 | 0.0385 | [0.0238, 0.0505] | 0.0571 | 0.0417 | 0.0263 | 0.0490 | 0.0296 | yes | 2 | yes | yes | yes |
| #172 | `high/buf0.0/cl3/str0.5` | 1737 | 0.0354 | [0.0259, 0.0427] | 0.0369 | 0.0375 | 0.0193 | 0.0385 | 0.0299 | yes | 4 | yes | yes | yes |
| #173 | `high/buf0.0/cl3/str0.75` | 1307 | 0.0351 | [0.0221, 0.0499] | 0.0211 | 0.0426 | 0.0125 | 0.0392 | 0.0310 | yes | 3 | yes | yes | yes |
| #174 | `high/buf0.0/cl3/invmid` | 2248 | 0.0417 | [0.0329, 0.0503] | 0.0503 | 0.0415 | 0.0223 | 0.0430 | 0.0403 | yes | 2 | yes | yes | yes |
| #175 | `high/buf1.0/cl1/ref` | 2683 | 0.0367 | [0.0276, 0.0474] | 0.0567 | 0.0304 | 0.0223 | 0.0443 | 0.0251 | yes | 5 | yes | yes | yes |
| #176 | `high/buf1.0/cl1/vol1.0` | 1757 | 0.0432 | [0.0296, 0.0537] | 0.0598 | 0.0436 | 0.0167 | 0.0433 | 0.0427 | yes | 5 | yes | yes | yes |
| #177 | `high/buf1.0/cl1/vol1.5` | 298 | 0.0317 | [0.0124, 0.0517] | 0.0414 | 0.0050 | 0.0206 | 0.0131 | 0.0493 | yes | 4 | yes | yes | yes |
| #178 | `high/buf1.0/cl1/ath` | 1392 | 0.0364 | [0.0239, 0.0492] | 0.0801 | 0.0283 | 0.0206 | 0.0398 | 0.0288 | yes | 3 | yes | yes | yes |
| #179 | `high/buf1.0/cl1/str0.5` | 2363 | 0.0344 | [0.0258, 0.0440] | 0.0567 | 0.0286 | 0.0197 | 0.0401 | 0.0268 | yes | 5 | yes | yes | yes |
| #180 | `high/buf1.0/cl1/str0.75` | 1917 | 0.0331 | [0.0217, 0.0436] | 0.0567 | 0.0285 | 0.0120 | 0.0393 | 0.0218 | yes | 4 | yes | yes | yes |
| #181 | `high/buf1.0/cl1/invmid` | 2683 | 0.0367 | [0.0276, 0.0474] | 0.0567 | 0.0304 | 0.0223 | 0.0443 | 0.0251 | yes | 3 | yes | yes | yes |
| #182 | `high/buf1.0/cl2/ref` | 2374 | 0.0377 | [0.0292, 0.0483] | 0.0445 | 0.0400 | 0.0192 | 0.0390 | 0.0364 | yes | 6 | yes | yes | yes |
| #183 | `high/buf1.0/cl2/vol1.0` | 1446 | 0.0364 | [0.0253, 0.0493] | 0.0419 | 0.0372 | 0.0189 | 0.0308 | 0.0417 | yes | 6 | yes | yes | yes |
| #184 | `high/buf1.0/cl2/vol1.5` | 245 | 0.0190 | [-0.0190, 0.0449] | 0.0236 | 0.0157 | -0.0441 | -0.0077 | 0.0320 | yes | 5 | yes | yes | yes |
| #185 | `high/buf1.0/cl2/ath` | 1171 | 0.0366 | [0.0227, 0.0491] | 0.0622 | 0.0362 | 0.0191 | 0.0381 | 0.0353 | yes | 4 | yes | yes | yes |
| #186 | `high/buf1.0/cl2/str0.5` | 1810 | 0.0375 | [0.0278, 0.0464] | 0.0635 | 0.0380 | 0.0179 | 0.0358 | 0.0378 | yes | 6 | yes | yes | yes |
| #187 | `high/buf1.0/cl2/str0.75` | 1266 | 0.0335 | [0.0233, 0.0443] | 0.0500 | 0.0309 | 0.0107 | 0.0277 | 0.0404 | yes | 5 | yes | yes | yes |
| #188 | `high/buf1.0/cl2/invmid` | 2374 | 0.0377 | [0.0292, 0.0483] | 0.0445 | 0.0400 | 0.0192 | 0.0390 | 0.0364 | yes | 4 | yes | yes | yes |
| #189 | `high/buf1.0/cl3/ref` | 2077 | 0.0378 | [0.0299, 0.0470] | 0.0417 | 0.0390 | 0.0197 | 0.0399 | 0.0351 | yes | 5 | yes | yes | yes |
| #190 | `high/buf1.0/cl3/vol1.0` | 1255 | 0.0346 | [0.0267, 0.0489] | 0.0159 | 0.0393 | 0.0303 | 0.0378 | 0.0291 | yes | 5 | yes | yes | yes |
| #191 | `high/buf1.0/cl3/vol1.5` | 203 | 0.0337 | [0.0086, 0.0637] | 0.0175 | 0.0267 | 0.0500 | 0.0136 | 0.0522 | yes | 4 | yes | yes | yes |
| #192 | `high/buf1.0/cl3/ath` | 982 | 0.0373 | [0.0217, 0.0494] | 0.0674 | 0.0370 | 0.0263 | 0.0517 | 0.0221 | yes | 3 | yes | yes | yes |
| #193 | `high/buf1.0/cl3/str0.5` | 1564 | 0.0349 | [0.0250, 0.0411] | 0.0346 | 0.0366 | 0.0164 | 0.0371 | 0.0293 | yes | 5 | yes | yes | yes |
| #194 | `high/buf1.0/cl3/str0.75` | 1141 | 0.0327 | [0.0169, 0.0424] | 0.0295 | 0.0347 | 0.0102 | 0.0332 | 0.0315 | yes | 4 | yes | yes | yes |
| #195 | `high/buf1.0/cl3/invmid` | 2077 | 0.0378 | [0.0299, 0.0470] | 0.0417 | 0.0390 | 0.0197 | 0.0399 | 0.0351 | yes | 3 | yes | yes | yes |
| #196 | `high/buf3.0/cl1/ref` | 2217 | 0.0349 | [0.0244, 0.0469] | 0.0479 | 0.0328 | 0.0182 | 0.0415 | 0.0268 | yes | 4 | yes | yes | yes |
| #197 | `high/buf3.0/cl1/vol1.0` | 1422 | 0.0401 | [0.0238, 0.0530] | 0.0494 | 0.0461 | 0.0051 | 0.0400 | 0.0430 | yes | 4 | yes | yes | yes |
| #198 | `high/buf3.0/cl1/vol1.5` | 222 | 0.0276 | [0.0016, 0.0522] | 0.0494 | -0.0019 | 0.0341 | 0.0047 | 0.0334 | yes | 3 | yes | yes | yes |
| #199 | `high/buf3.0/cl1/ath` | 1167 | 0.0287 | [0.0176, 0.0431] | 0.0715 | 0.0245 | 0.0124 | 0.0337 | 0.0220 | yes | 2 | yes | yes | yes |
| #200 | `high/buf3.0/cl1/str0.5` | 1957 | 0.0330 | [0.0203, 0.0426] | 0.0494 | 0.0257 | 0.0118 | 0.0407 | 0.0221 | yes | 4 | yes | yes | yes |
| #201 | `high/buf3.0/cl1/str0.75` | 1554 | 0.0294 | [0.0162, 0.0415] | 0.0582 | 0.0233 | 0.0020 | 0.0371 | 0.0184 | yes | 3 | yes | yes | yes |
| #202 | `high/buf3.0/cl1/invmid` | 2217 | 0.0349 | [0.0244, 0.0469] | 0.0479 | 0.0328 | 0.0182 | 0.0415 | 0.0268 | yes | 2 | yes | yes | yes |
| #203 | `high/buf3.0/cl2/ref` | 1947 | 0.0351 | [0.0275, 0.0429] | 0.0491 | 0.0388 | 0.0175 | 0.0358 | 0.0350 | yes | 5 | yes | yes | yes |
| #204 | `high/buf3.0/cl2/vol1.0` | 1092 | 0.0327 | [0.0238, 0.0460] | 0.0300 | 0.0391 | 0.0206 | 0.0271 | 0.0417 | yes | 5 | yes | yes | yes |
| #205 | `high/buf3.0/cl2/vol1.5` | 177 | 0.0307 | [-0.0100, 0.0620] | 0.0190 | 0.0449 | ins. | 0.0045 | 0.0449 | yes | 4 | yes | no | no |
| #206 | `high/buf3.0/cl2/ath` | 959 | 0.0317 | [0.0222, 0.0447] | 0.0841 | 0.0276 | 0.0135 | 0.0368 | 0.0263 | yes | 3 | yes | yes | yes |
| #207 | `high/buf3.0/cl2/str0.5` | 1387 | 0.0309 | [0.0228, 0.0396] | 0.0589 | 0.0317 | 0.0094 | 0.0309 | 0.0310 | yes | 5 | yes | yes | yes |
| #208 | `high/buf3.0/cl2/str0.75` | 899 | 0.0284 | [0.0160, 0.0380] | 0.0353 | 0.0267 | 0.0046 | 0.0274 | 0.0301 | yes | 4 | yes | yes | yes |
| #209 | `high/buf3.0/cl2/invmid` | 1947 | 0.0351 | [0.0275, 0.0429] | 0.0491 | 0.0388 | 0.0175 | 0.0358 | 0.0350 | yes | 3 | yes | yes | yes |
| #210 | `high/buf3.0/cl3/ref` | 1685 | 0.0347 | [0.0239, 0.0450] | 0.0417 | 0.0360 | 0.0174 | 0.0384 | 0.0246 | yes | 4 | yes | yes | yes |
| #211 | `high/buf3.0/cl3/vol1.0` | 901 | 0.0291 | [0.0149, 0.0404] | 0.0289 | 0.0360 | 0.0076 | 0.0369 | 0.0133 | yes | 4 | yes | yes | yes |
| #212 | `high/buf3.0/cl3/vol1.5` | 123 | 0.0264 | [-0.0215, 0.0761] | 0.0159 | 0.0358 | ins. | -0.0049 | 0.0659 | yes | 3 | yes | no | no |
| #213 | `high/buf3.0/cl3/ath` | 768 | 0.0375 | [0.0214, 0.0493] | 0.0648 | 0.0397 | 0.0240 | 0.0523 | 0.0137 | yes | 2 | yes | yes | yes |
| #214 | `high/buf3.0/cl3/str0.5` | 1173 | 0.0315 | [0.0167, 0.0430] | 0.0222 | 0.0392 | 0.0122 | 0.0371 | 0.0187 | yes | 4 | yes | yes | yes |
| #215 | `high/buf3.0/cl3/str0.75` | 773 | 0.0299 | [0.0124, 0.0420] | 0.0121 | 0.0417 | -0.0136 | 0.0331 | 0.0235 | yes | 3 | yes | yes | yes |
| #216 | `high/buf3.0/cl3/invmid` | 1685 | 0.0347 | [0.0239, 0.0450] | 0.0417 | 0.0360 | 0.0174 | 0.0384 | 0.0246 | yes | 2 | yes | yes | yes |

## Heat maps (slices through the reference configuration)

Heat map `buffer` (rows) x `closes` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| buffer \ closes | 1 | 2 | 3 |
|---|---|---|---|
| 0 | 0.0338 | 0.0352 | 0.0320 |
| 1 | 0.0364 | 0.0322 | 0.0350 |
| 3 | 0.0349 | 0.0310 | 0.0404 |

Heat map `buffer` (rows) x `vol_mult` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| buffer \ vol_mult | off | 1 | 1.5 |
|---|---|---|---|
| 0 | 0.0338 | 0.0403 | 0.0262 |
| 1 | 0.0364 | 0.0400 | 0.0304 |
| 3 | 0.0349 | 0.0417 | 0.0494 |

Heat map `buffer` (rows) x `strength` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| buffer \ strength | off | 0.5 | 0.75 |
|---|---|---|---|
| 0 | 0.0338 | 0.0325 | 0.0312 |
| 1 | 0.0364 | 0.0359 | 0.0344 |
| 3 | 0.0349 | 0.0341 | 0.0277 |

Heat map `closes` (rows) x `vol_mult` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| closes \ vol_mult | off | 1 | 1.5 |
|---|---|---|---|
| 1 | 0.0338 | 0.0403 | 0.0262 |
| 2 | 0.0352 | 0.0315 | -0.0024 |
| 3 | 0.0320 | 0.0314 | 0.0260 |

Heat map `closes` (rows) x `strength` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| closes \ strength | off | 0.5 | 0.75 |
|---|---|---|---|
| 1 | 0.0338 | 0.0325 | 0.0312 |
| 2 | 0.0352 | 0.0324 | 0.0307 |
| 3 | 0.0320 | 0.0289 | 0.0286 |

Heat map `vol_mult` (rows) x `strength` (columns), other parameters at the reference; primary objective (dev); `-` = not evaluated; `ins.` = insufficient sample

| vol_mult \ strength | off | 0.5 | 0.75 |
|---|---|---|---|
| off | 0.0338 | 0.0325 | 0.0312 |
| 1 | 0.0403 | - | - |
| 1.5 | 0.0262 | - | - |

