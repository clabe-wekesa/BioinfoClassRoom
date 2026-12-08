import numpy as np
import pandas as pd
from IPython.display import display


def fill_matrix(seq1, seq2, match=1, mismatch=-1, gap=-2):
    """Fill and display the global alignment scoring matrix."""
    if not all(isinstance(value, (int, np.integer)) for value in (match, mismatch, gap)):
        raise ValueError("Scoring parameters must be integers")
    rows = len(seq1) + 1
    cols = len(seq2) + 1
    dp = np.zeros((rows, cols), dtype=int)

    # Initialize the first row and column
    for j in range(cols):
        dp[0, j] = j * gap
    for i in range(rows):
        dp[i, 0] = i * gap

    # Fill the scoring matrix
    for j in range(1, cols):
        for i in range(1, rows):
            if seq1[i-1] == seq2[j-1]:
                score = match
            else:
                score = mismatch
            diagonal = dp[i-1, j-1] + score
            above = dp[i-1, j] + gap
            left = dp[i, j-1] + gap
            dp[i, j] = max(diagonal, above, left)

    matrix = pd.DataFrame(dp, index=['-'] + list(seq1),
                          columns=['-'] + list(seq2))
    matrix.attrs.update(match=match, mismatch=mismatch, gap=gap,
                        seq1=seq1, seq2=seq2)
    display(matrix)
    return matrix



def traceback(seq1, seq2, matrix):
    """Reconstruct and display one optimal global alignment
    together with its highlighted traceback matrix."""

    if seq1 != matrix.attrs['seq1'] or seq2 != matrix.attrs['seq2']:
        raise ValueError('Sequences do not match the scoring matrix')

    match = matrix.attrs['match']
    mismatch = matrix.attrs['mismatch']
    gap = matrix.attrs['gap']

    dp = matrix.to_numpy()

    i = len(seq1)
    j = len(seq2)

    alignment1 = ''
    alignment2 = ''

    # Create a separate matrix for displaying traceback
    traceback_matrix = pd.DataFrame(dp.copy()).astype(str)

    # Create a matrix for background colours
    colours = np.full(dp.shape, '', dtype=object)

    # Traceback starts at the bottom-right cell
    while i > 0 or j > 0:

        # Determine match or mismatch score
        if i > 0 and j > 0:
            if seq1[i-1] == seq2[j-1]:
                score = match
            else:
                score = mismatch

        # Highlight the current cell
        colours[i, j] = (
            'background-color: lightblue; '
            'color: black; font-weight: bold'
        )

        # Diagonal movement
        if i > 0 and j > 0 and dp[i, j] == dp[i-1, j-1] + score:

            traceback_matrix.iat[i, j] = f'{dp[i, j]} ↖'

            alignment1 += seq1[i-1]
            alignment2 += seq2[j-1]

            i -= 1
            j -= 1

        # Upward movement
        elif i > 0 and dp[i, j] == dp[i-1, j] + gap:

            traceback_matrix.iat[i, j] = f'{dp[i, j]} ↑'

            alignment1 += seq1[i-1]
            alignment2 += '-'

            i -= 1

        # Leftward movement
        elif j > 0 and dp[i, j] == dp[i, j-1] + gap:

            traceback_matrix.iat[i, j] = f'{dp[i, j]} ←'

            alignment1 += '-'
            alignment2 += seq2[j-1]

            j -= 1

        else:
            raise ValueError('Invalid traceback position')

    # Highlight the starting cell (bottom-right)
    colours[-1, -1] = (
        'background-color: darkorange; '
        'color: white; font-weight: bold'
    )

    # Highlight the ending cell (top-left)
    colours[0, 0] = (
        'background-color: green; '
        'color: white; font-weight: bold'
    )

    # Display the traceback matrix
    row_labels = ['-'] + list(seq1)
    col_labels = ['-'] + list(seq2)

    styled_matrix = (
        traceback_matrix.style
        .apply(lambda data: colours, axis=None)
        .format_index(lambda x: row_labels[x], axis=0)
        .format_index(lambda x: col_labels[x], axis=1)
        .set_properties(**{
            'text-align': 'center',
            'border': '1px solid grey',
            'min-width': '45px'
        })
        .set_caption('Optimal Traceback Path')
    )

    display(styled_matrix)

    # Reverse the reconstructed sequences
    alignment1 = alignment1[::-1]
    alignment2 = alignment2[::-1]

    # Create symbols showing matches, mismatches and gaps
    symbols = ''

    for a, b in zip(alignment1, alignment2):
        if a == '-' or b == '-':
            symbols += ' '
        elif a == b:
            symbols += '|'
        else:
            symbols += '×'

    # Display the final alignment
    print('\nOptimal Global Alignment\n')

    print(alignment1)
    print(symbols)
    print(alignment2)

    #print('\nAlignment score:', dp[-1, -1])

    return alignment1, alignment2

