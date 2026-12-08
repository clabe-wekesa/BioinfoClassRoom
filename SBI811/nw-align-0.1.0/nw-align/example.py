from bioinfoclassroom.needleman_wunsch import fill_matrix, traceback

seq1 = 'TCTGCA'
seq2 = 'TACAGA'
dp = fill_matrix(seq1, seq2, match=1, mismatch=-1, gap=-2)
alignment1, alignment2 = traceback(seq1, seq2, dp)
