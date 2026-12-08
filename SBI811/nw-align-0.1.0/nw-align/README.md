# BioinfoClassRoom

BioinfoClassRoom is an educational Python package designed to simplify the
teaching and learning of bioinformatics, computational biology and biological
data analysis.

The package provides beginner-friendly implementations of bioinformatics
algorithms with customizable parameters and interpretable results.

## Installation

```bash
python -m pip install bioinfoclassroom
```

To update an existing installation:

```bash
python -m pip install --upgrade bioinfoclassroom
```

Requires Python 3.9 or later. Dependencies are installed automatically.

## Available algorithms

### Needleman–Wunsch global sequence alignment

The Needleman–Wunsch algorithm finds an optimal global alignment of two
sequences using user-defined scores for matches, mismatches and gaps.

```python
from bioinfoclassroom.needleman_wunsch import fill_matrix, traceback

seq1 = "TCTGCA"
seq2 = "TACAGA"

# Fill and display the scoring matrix
matrix = fill_matrix(seq1, seq2, match=1, mismatch=-1, gap=-2)

# Display the traceback matrix and reconstruct the alignment
alignment1, alignment2 = traceback(seq1, seq2, matrix)
```

#### Scoring parameters

| Parameter | Default | Description |
| --- | ---: | --- |
| `match` | 1 | Score for matching characters |
| `mismatch` | -1 | Score for different characters |
| `gap` | -2 | Score for each gap character |

The scoring parameters must be integers.

#### Scoring matrix

`fill_matrix()` initializes the first row and column, fills the dynamic
programming scoring matrix and displays it automatically. It returns a
Pandas DataFrame containing the scores and the scoring parameters needed
for traceback. Users do not need to import Pandas themselves.

#### Traceback matrix

`traceback()` displays the scoring matrix with directional arrows along
one optimal traceback path, from the bottom-right cell to the top-left cell.

| Arrow | Movement | Interpretation |
| --- | --- | --- |
| ↖ | Diagonal | Match or mismatch |
| ↑ | Upward | Gap in sequence 2 |
| ← | Leftward | Gap in sequence 1 |

Example traceback matrix (plain-text representation):

```text
     -     T     A     C     A     G     A
-    0    -2    -4    -6    -8   -10   -12
T   -2   1 ↖  -1 ←    -3    -5    -7    -9
C   -4    -1     0   0 ↖    -2    -4    -6
T   -6    -3    -2    -1  -1 ↖    -3    -5
G   -8    -5    -4    -3    -2   0 ↖    -2
C  -10    -7    -6    -3    -4  -2 ↑    -1
A  -12    -9    -6    -5    -2    -4  -1 ↖
```

In Jupyter Notebook, the traceback path is highlighted in colour:
orange for the starting cell, blue for the path and green for the ending
cell. In a regular Python terminal, the traceback is displayed as a
plain-text matrix with arrows.

The original numeric scoring matrix is not modified.

#### Optimal alignment

```text
Optimal Global Alignment

T-CTGCA
| |×| |
TACAG-A

Alignment score: -1
```

The symbol `|` indicates a match, `×` indicates a mismatch, and a blank
indicates a gap. The alignment strings themselves use `-` for gaps.

The function returns the two aligned sequences as strings. If multiple
equally optimal alignments exist, one is selected using diagonal, upward,
then leftward priority.

## What's new in version 0.1.1

- Automatic display of the traceback matrix with directional arrows.
- Colour-highlighted traceback path in Jupyter Notebook.
- Plain-text traceback matrix for terminal users.
- Automatic selection of the display format.
- Alignment symbols for matches, mismatches and gaps.
- Existing function names, scoring parameters and return values retained.

## Target audience

- Bioinformatics students
- Computational biology students
- Lecturers and instructors
- Biological researchers
- Beginners in Python programming

## Author

Clabe Wekesa
