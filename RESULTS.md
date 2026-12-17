# Shared results

Built automatically from the results issues; do not edit by hand. Figures are self-reported and not verified.
Each submission is shown by its issue number, never by its author.

## Default setup (no context-saving settings declared)

### Charts

```mermaid
xychart-beta
    title "claude-opus-5-5: Shell command result, characters (mean)"
    x-axis ["2.1.347"]
    y-axis "median across submissions"
    bar [545]
```

```mermaid
xychart-beta
    title "claude-opus-5-5: Tool result characters per call"
    x-axis ["2.1.347"]
    y-axis "median across submissions"
    bar [389]
```

```mermaid
xychart-beta
    title "claude-opus-5-5: Context growth per call, tokens"
    x-axis ["2.1.347"]
    y-axis "median across submissions"
    bar [642]
```

```mermaid
xychart-beta
    title "claude-sonnet-5-5: Shell command result, characters (mean)"
    x-axis ["2.1.347", "2.1.348", "2.1.351"]
    y-axis "median across submissions"
    bar [1453, 1833, 1242]
```

```mermaid
xychart-beta
    title "claude-sonnet-5-5: Tool result characters per call"
    x-axis ["2.1.347", "2.1.348", "2.1.351"]
    y-axis "median across submissions"
    bar [940, 1557, 989]
```

```mermaid
xychart-beta
    title "claude-sonnet-5-5: Context growth per call, tokens"
    x-axis ["2.1.347", "2.1.348", "2.1.351"]
    y-axis "median across submissions"
    bar [658, 728, 702]
```

### Median across submissions

| version | model | surface | submissions | calls per conversation | shell result, chars (mean) | tool chars per call | context growth per call | max context per conversation |
|---|---|---|---:|---:|---:|---:|---:|---:|
| 2.1.347 | claude-opus-5-5 | cli | 1 | 93 | 545 | 389 | 642 | 118,453 |
| 2.1.347 | claude-sonnet-5-5 | cli | 1 | 38 | 1,453 | 940 | 658 | 61,221 |
| 2.1.348 | claude-sonnet-5-5 | cli | 1 | 33 | 1,833 | 1,557 | 728 | 99,349 |
| 2.1.351 | claude-sonnet-5-5 | cli | 1 | 11 | 1,242 | 989 | 702 | 49,464 |

### Each submission

| # | script | os | version | model | surface | calls per conversation | shell result, chars (mean) | tool chars per call | context growth per call | max context per conversation |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|
| #3 | 1.0.0 | linux | 2.1.347 | claude-opus-5-5 | cli | 93 | 545 | 389 | 642 | 118,453 |
| #3 | 1.0.0 | linux | 2.1.347 | claude-sonnet-5-5 | cli | 38 | 1,453 | 940 | 658 | 61,221 |
| #3 | 1.0.0 | linux | 2.1.348 | claude-sonnet-5-5 | cli | 33 | 1,833 | 1,557 | 728 | 99,349 |
| #3 | 1.0.0 | linux | 2.1.351 | claude-sonnet-5-5 | cli | 11 | 1,242 | 989 | 702 | 49,464 |

## With context-saving settings

### Charts

```mermaid
xychart-beta
    title "claude-fable-5: Shell command result, characters (mean)"
    x-axis ["2.1.219", "2.1.222", "2.1.227"]
    y-axis "median across submissions"
    bar [1247, 1043, 1317]
```

```mermaid
xychart-beta
    title "claude-fable-5: Tool result characters per call"
    x-axis ["2.1.219", "2.1.222", "2.1.227"]
    y-axis "median across submissions"
    bar [1977, 1456, 3712]
```

```mermaid
xychart-beta
    title "claude-fable-5: Context growth per call, tokens"
    x-axis ["2.1.219", "2.1.222", "2.1.227"]
    y-axis "median across submissions"
    bar [1310, 816, 868]
```

```mermaid
xychart-beta
    title "claude-fable-5-2: Shell command result, characters (mean)"
    x-axis ["2.1.333", "2.1.337", "2.1.339", "2.1.346"]
    y-axis "median across submissions"
    bar [826, 2841, 1559, 2348]
```

```mermaid
xychart-beta
    title "claude-fable-5-2: Tool result characters per call"
    x-axis ["2.1.333", "2.1.337", "2.1.339", "2.1.346"]
    y-axis "median across submissions"
    bar [804, 4640, 2510, 2129]
```

```mermaid
xychart-beta
    title "claude-fable-5-2: Context growth per call, tokens"
    x-axis ["2.1.333", "2.1.337", "2.1.339", "2.1.346"]
    y-axis "median across submissions"
    bar [1575, 1826, 1410, 1642]
```

```mermaid
xychart-beta
    title "claude-opus-4-8: Shell command result, characters (mean)"
    x-axis ["2.1.337", "2.1.339"]
    y-axis "median across submissions"
    bar [683, 1459]
```

```mermaid
xychart-beta
    title "claude-opus-4-8: Tool result characters per call"
    x-axis ["2.1.337", "2.1.339"]
    y-axis "median across submissions"
    bar [2322, 1716]
```

```mermaid
xychart-beta
    title "claude-opus-4-8: Context growth per call, tokens"
    x-axis ["2.1.337", "2.1.339"]
    y-axis "median across submissions"
    bar [2612, 1519]
```

```mermaid
xychart-beta
    title "claude-opus-5: Shell command result, characters (mean)"
    x-axis ["2.1.219", "2.1.221", "2.1.222", "2.1.227", "2.1.229", "2.1.234", "2.1.237", "2.1.241"]
    y-axis "median across submissions"
    bar [1200, 1271, 1365, 1696, 1747, 1768, 2578, 3417]
```

```mermaid
xychart-beta
    title "claude-opus-5: Tool result characters per call"
    x-axis ["2.1.219", "2.1.221", "2.1.222", "2.1.227", "2.1.229", "2.1.234", "2.1.237", "2.1.241"]
    y-axis "median across submissions"
    bar [1486, 1249, 1541, 1900, 1890, 1489, 1886, 2584]
```

```mermaid
xychart-beta
    title "claude-opus-5: Context growth per call, tokens"
    x-axis ["2.1.219", "2.1.221", "2.1.222", "2.1.227", "2.1.229", "2.1.234", "2.1.237", "2.1.241"]
    y-axis "median across submissions"
    bar [833, 1100, 712, 727, 793, 862, 805, 1105]
```

```mermaid
xychart-beta
    title "claude-opus-5-5: Shell command result, characters (mean)"
    x-axis ["2.1.296", "2.1.300", "2.1.301", "2.1.308", "2.1.309", "2.1.323", "2.1.328", "2.1.330", "2.1.331", "2.1.332", "2.1.333", "2.1.337", "2.1.339", "2.1.346", "2.1.347", "2.1.350"]
    y-axis "median across submissions"
    bar [2411, 796, 1337, 1719, 2101, 1602, 2417, 1864, 1277, 2137, 1383, 1624, 1272, 5329, 2701, 1193]
```

```mermaid
xychart-beta
    title "claude-opus-5-5: Tool result characters per call"
    x-axis ["2.1.296", "2.1.300", "2.1.301", "2.1.308", "2.1.309", "2.1.323", "2.1.328", "2.1.330", "2.1.331", "2.1.332", "2.1.333", "2.1.337", "2.1.339", "2.1.346", "2.1.347", "2.1.350"]
    y-axis "median across submissions"
    bar [1583, 437, 1073, 1592, 1928, 1602, 2247, 1972, 1109, 1867, 1486, 1769, 2011, 7439, 1797, 1898]
```

```mermaid
xychart-beta
    title "claude-opus-5-5: Context growth per call, tokens"
    x-axis ["2.1.296", "2.1.300", "2.1.301", "2.1.308", "2.1.309", "2.1.323", "2.1.328", "2.1.330", "2.1.331", "2.1.332", "2.1.333", "2.1.337", "2.1.339", "2.1.346", "2.1.347", "2.1.350"]
    y-axis "median across submissions"
    bar [1506, 924, 1262, 1366, 1177, 1424, 1456, 1321, 1454, 1251, 1290, 1388, 1422, 2760, 1282, 1225]
```

```mermaid
xychart-beta
    title "claude-sonnet-5: Shell command result, characters (mean)"
    x-axis ["2.1.215"]
    y-axis "median across submissions"
    bar [1389]
```

```mermaid
xychart-beta
    title "claude-sonnet-5: Tool result characters per call"
    x-axis ["2.1.215"]
    y-axis "median across submissions"
    bar [2881]
```

```mermaid
xychart-beta
    title "claude-sonnet-5: Context growth per call, tokens"
    x-axis ["2.1.215"]
    y-axis "median across submissions"
    bar [1532]
```

```mermaid
xychart-beta
    title "claude-sonnet-5-5: Shell command result, characters (mean)"
    x-axis ["2.1.331", "2.1.332", "2.1.333", "2.1.334", "2.1.335", "2.1.336", "2.1.337", "2.1.346", "2.1.347", "2.1.348"]
    y-axis "median across submissions"
    bar [2074, 2322, 1825, 2327, 4769, 5737, 1948, 3580, 4113, 2504]
```

```mermaid
xychart-beta
    title "claude-sonnet-5-5: Tool result characters per call"
    x-axis ["2.1.331", "2.1.332", "2.1.333", "2.1.334", "2.1.335", "2.1.336", "2.1.337", "2.1.346", "2.1.347", "2.1.348"]
    y-axis "median across submissions"
    bar [2033, 2209, 1701, 2437, 5180, 6769, 1963, 3641, 3948, 2825]
```

```mermaid
xychart-beta
    title "claude-sonnet-5-5: Context growth per call, tokens"
    x-axis ["2.1.331", "2.1.332", "2.1.333", "2.1.334", "2.1.335", "2.1.336", "2.1.337", "2.1.346", "2.1.347", "2.1.348"]
    y-axis "median across submissions"
    bar [1437, 1180, 1294, 1138, 2354, 2423, 1188, 1476, 2056, 2274]
```

### Median across submissions

| version | model | surface | submissions | calls per conversation | shell result, chars (mean) | tool chars per call | context growth per call | max context per conversation |
|---|---|---|---:|---:|---:|---:|---:|---:|
| 2.1.215 | claude-sonnet-5 | claude-desktop | 1 | 153 | 1,389 | 2,881 | 1,532 | 471,118 |
| 2.1.219 | claude-fable-5 | claude-desktop | 1 | 155 | 1,247 | 1,977 | 1,310 | 410,618 |
| 2.1.219 | claude-opus-5 | claude-desktop | 1 | 220 | 1,200 | 1,486 | 833 | 452,994 |
| 2.1.221 | claude-opus-5 | claude-desktop | 1 | 231 | 1,271 | 1,249 | 1,100 | 688,293 |
| 2.1.222 | claude-fable-5 | claude-desktop | 1 | 246 | 1,043 | 1,456 | 816 | 587,904 |
| 2.1.222 | claude-opus-5 | claude-desktop | 1 | 234 | 1,365 | 1,541 | 712 | 404,975 |
| 2.1.227 | claude-fable-5 | claude-desktop | 1 | 155 | 1,317 | 3,712 | 868 | 495,804 |
| 2.1.227 | claude-opus-5 | claude-desktop | 1 | 239 | 1,696 | 1,900 | 727 | 492,042 |
| 2.1.229 | claude-opus-5 | claude-desktop | 1 | 171 | 1,747 | 1,890 | 793 | 364,430 |
| 2.1.234 | claude-opus-5 | claude-desktop | 1 | 251 | 1,768 | 1,489 | 862 | 484,743 |
| 2.1.237 | claude-opus-5 | claude-desktop | 1 | 152 | 2,578 | 1,886 | 805 | 342,944 |
| 2.1.241 | claude-opus-5 | claude-desktop | 1 | 86 | 3,417 | 2,584 | 1,105 | 256,820 |
| 2.1.296 | claude-opus-5-5 | claude-vscode | 1 | 122 | 2,411 | 1,583 | 1,506 | 300,090 |
| 2.1.300 | claude-opus-5-5 | claude-vscode | 1 | 36 | 796 | 437 | 924 | 363,396 |
| 2.1.301 | claude-opus-5-5 | claude-vscode | 1 | 80 | 1,337 | 1,073 | 1,262 | 382,744 |
| 2.1.308 | claude-opus-5-5 | claude-desktop | 1 | 46 | 1,719 | 1,592 | 1,366 | 236,018 |
| 2.1.309 | claude-opus-5-5 | claude-desktop | 1 | 94 | 2,101 | 1,928 | 1,177 | 327,628 |
| 2.1.323 | claude-opus-5-5 | cli | 1 | 90 | 1,602 | 1,602 | 1,424 | 226,832 |
| 2.1.328 | claude-opus-5-5 | claude-vscode | 1 | 56 | 2,417 | 2,247 | 1,456 | 469,775 |
| 2.1.330 | claude-opus-5-5 | claude-vscode | 1 | 176 | 1,864 | 1,972 | 1,321 | 476,925 |
| 2.1.331 | claude-opus-5-5 | cli | 1 | 138 | 1,277 | 1,109 | 1,454 | 426,300 |
| 2.1.331 | claude-sonnet-5-5 | cli | 1 | 275 | 2,074 | 2,033 | 1,437 | 826,148 |
| 2.1.332 | claude-opus-5-5 | claude-vscode | 1 | 117 | 2,137 | 1,867 | 1,251 | 621,460 |
| 2.1.332 | claude-sonnet-5-5 | cli | 1 | 64 | 2,322 | 2,209 | 1,180 | 165,543 |
| 2.1.333 | claude-fable-5-2 | claude-vscode | 1 | 100 | 826 | 804 | 1,575 | 594,131 |
| 2.1.333 | claude-opus-5-5 | claude-vscode | 1 | 212 | 1,383 | 1,486 | 1,290 | 591,051 |
| 2.1.333 | claude-sonnet-5-5 | cli | 1 | 79 | 1,825 | 1,701 | 1,294 | 201,405 |
| 2.1.334 | claude-sonnet-5-5 | cli | 1 | 83 | 2,327 | 2,437 | 1,138 | 246,791 |
| 2.1.335 | claude-sonnet-5-5 | cli | 1 | 60 | 4,769 | 5,180 | 2,354 | 302,376 |
| 2.1.336 | claude-sonnet-5-5 | cli | 1 | 37 | 5,737 | 6,769 | 2,423 | 241,801 |
| 2.1.337 | claude-fable-5-2 | claude-vscode | 1 | 12 | 2,841 | 4,640 | 1,826 | 136,094 |
| 2.1.337 | claude-opus-4-8 | claude-vscode | 1 | 129 | 683 | 2,322 | 2,612 | 681,600 |
| 2.1.337 | claude-opus-5-5 | claude-vscode | 1 | 166 | 1,624 | 1,769 | 1,388 | 583,958 |
| 2.1.337 | claude-sonnet-5-5 | cli | 1 | 10 | 1,948 | 1,963 | 1,188 | 87,810 |
| 2.1.339 | claude-fable-5-2 | claude-vscode | 2 | 104 | 1,559 | 2,510 | 1,410 | 369,518 |
| 2.1.339 | claude-opus-4-8 | claude-vscode | 1 | 36 | 1,459 | 1,716 | 1,519 | 366,219 |
| 2.1.339 | claude-opus-5-5 | claude-vscode | 2 | 144 | 1,272 | 2,011 | 1,422 | 506,434 |
| 2.1.346 | claude-fable-5-2 | claude-vscode | 1 | 24 | 2,348 | 2,129 | 1,642 | 322,140 |
| 2.1.346 | claude-opus-5-5 | claude-vscode | 1 | 89 | 5,329 | 7,439 | 2,760 | 645,803 |
| 2.1.346 | claude-sonnet-5-5 | cli | 1 | 19 | 3,580 | 3,641 | 1,476 | 104,712 |
| 2.1.347 | claude-opus-5-5 | claude-desktop | 1 | 37 | 2,701 | 1,797 | 1,282 | 192,546 |
| 2.1.347 | claude-sonnet-5-5 | cli | 1 | 12 | 4,113 | 3,948 | 2,056 | 79,615 |
| 2.1.348 | claude-sonnet-5-5 | cli | 1 | 10 | 2,504 | 2,825 | 2,274 | 67,716 |
| 2.1.350 | claude-opus-5-5 | claude-vscode | 1 | 23 | 1,193 | 1,898 | 1,225 | 139,193 |

### Each submission

| # | script | os | version | model | surface | calls per conversation | shell result, chars (mean) | tool chars per call | context growth per call | max context per conversation |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|
| #1 | 1.0.0 | windows | 2.1.296 | claude-opus-5-5 | claude-vscode | 122 | 2,411 | 1,583 | 1,506 | 300,090 |
| #1 | 1.0.0 | windows | 2.1.300 | claude-opus-5-5 | claude-vscode | 36 | 796 | 437 | 924 | 363,396 |
| #1 | 1.0.0 | windows | 2.1.301 | claude-opus-5-5 | claude-vscode | 80 | 1,337 | 1,073 | 1,262 | 382,744 |
| #1 | 1.0.0 | windows | 2.1.328 | claude-opus-5-5 | claude-vscode | 56 | 2,417 | 2,247 | 1,456 | 469,775 |
| #1 | 1.0.0 | windows | 2.1.330 | claude-opus-5-5 | claude-vscode | 176 | 1,864 | 1,972 | 1,321 | 476,925 |
| #1 | 1.0.0 | windows | 2.1.332 | claude-opus-5-5 | claude-vscode | 117 | 2,137 | 1,867 | 1,251 | 621,460 |
| #1 | 1.0.0 | windows | 2.1.333 | claude-fable-5-2 | claude-vscode | 100 | 826 | 804 | 1,575 | 594,131 |
| #1 | 1.0.0 | windows | 2.1.333 | claude-opus-5-5 | claude-vscode | 212 | 1,383 | 1,486 | 1,290 | 591,051 |
| #1 | 1.0.0 | windows | 2.1.337 | claude-fable-5-2 | claude-vscode | 12 | 2,841 | 4,640 | 1,826 | 136,094 |
| #1 | 1.0.0 | windows | 2.1.337 | claude-opus-4-8 | claude-vscode | 129 | 683 | 2,322 | 2,612 | 681,600 |
| #1 | 1.0.0 | windows | 2.1.337 | claude-opus-5-5 | claude-vscode | 166 | 1,624 | 1,769 | 1,388 | 583,958 |
| #1 | 1.0.0 | windows | 2.1.339 | claude-fable-5-2 | claude-vscode | 122 | 1,816 | 1,733 | 1,651 | 437,203 |
| #1 | 1.0.0 | windows | 2.1.339 | claude-opus-4-8 | claude-vscode | 36 | 1,459 | 1,716 | 1,519 | 366,219 |
| #1 | 1.0.0 | windows | 2.1.339 | claude-opus-5-5 | claude-vscode | 205 | 1,481 | 2,138 | 1,435 | 624,194 |
| #1 | 1.0.0 | windows | 2.1.346 | claude-fable-5-2 | claude-vscode | 24 | 2,348 | 2,129 | 1,642 | 322,140 |
| #1 | 1.0.0 | windows | 2.1.346 | claude-opus-5-5 | claude-vscode | 89 | 5,329 | 7,439 | 2,760 | 645,803 |
| #2 | 1.0.0 | macos | 2.1.215 | claude-sonnet-5 | claude-desktop | 153 | 1,389 | 2,881 | 1,532 | 471,118 |
| #2 | 1.0.0 | macos | 2.1.219 | claude-fable-5 | claude-desktop | 155 | 1,247 | 1,977 | 1,310 | 410,618 |
| #2 | 1.0.0 | macos | 2.1.219 | claude-opus-5 | claude-desktop | 220 | 1,200 | 1,486 | 833 | 452,994 |
| #2 | 1.0.0 | macos | 2.1.221 | claude-opus-5 | claude-desktop | 231 | 1,271 | 1,249 | 1,100 | 688,293 |
| #2 | 1.0.0 | macos | 2.1.222 | claude-fable-5 | claude-desktop | 246 | 1,043 | 1,456 | 816 | 587,904 |
| #2 | 1.0.0 | macos | 2.1.222 | claude-opus-5 | claude-desktop | 234 | 1,365 | 1,541 | 712 | 404,975 |
| #2 | 1.0.0 | macos | 2.1.227 | claude-fable-5 | claude-desktop | 155 | 1,317 | 3,712 | 868 | 495,804 |
| #2 | 1.0.0 | macos | 2.1.227 | claude-opus-5 | claude-desktop | 239 | 1,696 | 1,900 | 727 | 492,042 |
| #2 | 1.0.0 | macos | 2.1.229 | claude-opus-5 | claude-desktop | 171 | 1,747 | 1,890 | 793 | 364,430 |
| #2 | 1.0.0 | macos | 2.1.234 | claude-opus-5 | claude-desktop | 251 | 1,768 | 1,489 | 862 | 484,743 |
| #2 | 1.0.0 | macos | 2.1.237 | claude-opus-5 | claude-desktop | 152 | 2,578 | 1,886 | 805 | 342,944 |
| #2 | 1.0.0 | macos | 2.1.241 | claude-opus-5 | claude-desktop | 86 | 3,417 | 2,584 | 1,105 | 256,820 |
| #2 | 1.0.0 | macos | 2.1.308 | claude-opus-5-5 | claude-desktop | 46 | 1,719 | 1,592 | 1,366 | 236,018 |
| #2 | 1.0.0 | macos | 2.1.309 | claude-opus-5-5 | claude-desktop | 94 | 2,101 | 1,928 | 1,177 | 327,628 |
| #2 | 1.0.0 | macos | 2.1.323 | claude-opus-5-5 | cli | 90 | 1,602 | 1,602 | 1,424 | 226,832 |
| #2 | 1.0.0 | macos | 2.1.331 | claude-opus-5-5 | cli | 138 | 1,277 | 1,109 | 1,454 | 426,300 |
| #2 | 1.0.0 | macos | 2.1.331 | claude-sonnet-5-5 | cli | 275 | 2,074 | 2,033 | 1,437 | 826,148 |
| #2 | 1.0.0 | macos | 2.1.332 | claude-sonnet-5-5 | cli | 64 | 2,322 | 2,209 | 1,180 | 165,543 |
| #2 | 1.0.0 | macos | 2.1.333 | claude-sonnet-5-5 | cli | 79 | 1,825 | 1,701 | 1,294 | 201,405 |
| #2 | 1.0.0 | macos | 2.1.334 | claude-sonnet-5-5 | cli | 83 | 2,327 | 2,437 | 1,138 | 246,791 |
| #2 | 1.0.0 | macos | 2.1.335 | claude-sonnet-5-5 | cli | 60 | 4,769 | 5,180 | 2,354 | 302,376 |
| #2 | 1.0.0 | macos | 2.1.336 | claude-sonnet-5-5 | cli | 37 | 5,737 | 6,769 | 2,423 | 241,801 |
| #2 | 1.0.0 | macos | 2.1.337 | claude-sonnet-5-5 | cli | 10 | 1,948 | 1,963 | 1,188 | 87,810 |
| #2 | 1.0.0 | macos | 2.1.346 | claude-sonnet-5-5 | cli | 19 | 3,580 | 3,641 | 1,476 | 104,712 |
| #2 | 1.0.0 | macos | 2.1.347 | claude-sonnet-5-5 | cli | 12 | 4,113 | 3,948 | 2,056 | 79,615 |
| #2 | 1.0.0 | macos | 2.1.348 | claude-sonnet-5-5 | cli | 10 | 2,504 | 2,825 | 2,274 | 67,716 |
| #4 | 1.0.0 | windows | 2.1.339 | claude-fable-5-2 | claude-vscode | 87 | 1,302 | 3,287 | 1,168 | 301,832 |
| #4 | 1.0.0 | windows | 2.1.339 | claude-opus-5-5 | claude-vscode | 82 | 1,062 | 1,884 | 1,410 | 388,675 |
| #4 | 1.0.0 | windows | 2.1.347 | claude-opus-5-5 | claude-desktop | 37 | 2,701 | 1,797 | 1,282 | 192,546 |
| #4 | 1.0.0 | windows | 2.1.350 | claude-opus-5-5 | claude-vscode | 23 | 1,193 | 1,898 | 1,225 | 139,193 |
