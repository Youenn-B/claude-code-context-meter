# Shared results

Built automatically from the results issues; do not edit by hand. Figures are self-reported and not verified.
Each submission is shown by its issue number, never by its author.

## Default setup (no context-saving settings declared)

No submission yet.

## With context-saving settings

### Charts

```mermaid
xychart-beta
    title "claude-fable-5-2: Shell command result, characters (mean)"
    x-axis ["2.1.333", "2.1.337", "2.1.339", "2.1.346"]
    y-axis "median across submissions"
    bar [826, 2841, 1816, 2348]
```

```mermaid
xychart-beta
    title "claude-fable-5-2: Tool result characters per call"
    x-axis ["2.1.333", "2.1.337", "2.1.339", "2.1.346"]
    y-axis "median across submissions"
    bar [804, 4640, 1733, 2129]
```

```mermaid
xychart-beta
    title "claude-fable-5-2: Context growth per call, tokens"
    x-axis ["2.1.333", "2.1.337", "2.1.339", "2.1.346"]
    y-axis "median across submissions"
    bar [1575, 1826, 1651, 1642]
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
    title "claude-opus-5-5: Shell command result, characters (mean)"
    x-axis ["2.1.296", "2.1.300", "2.1.301", "2.1.328", "2.1.330", "2.1.332", "2.1.333", "2.1.337", "2.1.339", "2.1.346"]
    y-axis "median across submissions"
    bar [2411, 796, 1337, 2417, 1864, 2137, 1383, 1624, 1481, 5329]
```

```mermaid
xychart-beta
    title "claude-opus-5-5: Tool result characters per call"
    x-axis ["2.1.296", "2.1.300", "2.1.301", "2.1.328", "2.1.330", "2.1.332", "2.1.333", "2.1.337", "2.1.339", "2.1.346"]
    y-axis "median across submissions"
    bar [1583, 437, 1073, 2247, 1972, 1867, 1486, 1769, 2138, 7439]
```

```mermaid
xychart-beta
    title "claude-opus-5-5: Context growth per call, tokens"
    x-axis ["2.1.296", "2.1.300", "2.1.301", "2.1.328", "2.1.330", "2.1.332", "2.1.333", "2.1.337", "2.1.339", "2.1.346"]
    y-axis "median across submissions"
    bar [1506, 924, 1262, 1456, 1321, 1251, 1290, 1388, 1435, 2760]
```

### Median across submissions

| version | model | surface | submissions | calls per conversation | shell result, chars (mean) | tool chars per call | context growth per call | max context per conversation |
|---|---|---|---:|---:|---:|---:|---:|---:|
| 2.1.296 | claude-opus-5-5 | claude-vscode | 1 | 122 | 2,411 | 1,583 | 1,506 | 300,090 |
| 2.1.300 | claude-opus-5-5 | claude-vscode | 1 | 36 | 796 | 437 | 924 | 363,396 |
| 2.1.301 | claude-opus-5-5 | claude-vscode | 1 | 80 | 1,337 | 1,073 | 1,262 | 382,744 |
| 2.1.328 | claude-opus-5-5 | claude-vscode | 1 | 56 | 2,417 | 2,247 | 1,456 | 469,775 |
| 2.1.330 | claude-opus-5-5 | claude-vscode | 1 | 176 | 1,864 | 1,972 | 1,321 | 476,925 |
| 2.1.332 | claude-opus-5-5 | claude-vscode | 1 | 117 | 2,137 | 1,867 | 1,251 | 621,460 |
| 2.1.333 | claude-fable-5-2 | claude-vscode | 1 | 100 | 826 | 804 | 1,575 | 594,131 |
| 2.1.333 | claude-opus-5-5 | claude-vscode | 1 | 212 | 1,383 | 1,486 | 1,290 | 591,051 |
| 2.1.337 | claude-fable-5-2 | claude-vscode | 1 | 12 | 2,841 | 4,640 | 1,826 | 136,094 |
| 2.1.337 | claude-opus-4-8 | claude-vscode | 1 | 129 | 683 | 2,322 | 2,612 | 681,600 |
| 2.1.337 | claude-opus-5-5 | claude-vscode | 1 | 166 | 1,624 | 1,769 | 1,388 | 583,958 |
| 2.1.339 | claude-fable-5-2 | claude-vscode | 1 | 122 | 1,816 | 1,733 | 1,651 | 437,203 |
| 2.1.339 | claude-opus-4-8 | claude-vscode | 1 | 36 | 1,459 | 1,716 | 1,519 | 366,219 |
| 2.1.339 | claude-opus-5-5 | claude-vscode | 1 | 205 | 1,481 | 2,138 | 1,435 | 624,194 |
| 2.1.346 | claude-fable-5-2 | claude-vscode | 1 | 24 | 2,348 | 2,129 | 1,642 | 322,140 |
| 2.1.346 | claude-opus-5-5 | claude-vscode | 1 | 89 | 5,329 | 7,439 | 2,760 | 645,803 |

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
