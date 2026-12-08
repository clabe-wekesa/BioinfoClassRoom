import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
from bioinfoclassroom.needleman_wunsch import fill_matrix, traceback


class AlignmentTests(unittest.TestCase):
    def check_alignment(self, seq1, seq2, match=1, mismatch=-1, gap=-2):
        with patch('nw_align.alignment.display') as show, redirect_stdout(StringIO()):
            matrix = fill_matrix(seq1, seq2, match, mismatch, gap)
            show.assert_called_once()
            a, b = traceback(seq1, seq2, matrix)
        self.assertEqual(matrix.shape, (len(seq1)+1, len(seq2)+1))
        self.assertEqual(a.replace('-', ''), seq1)
        self.assertEqual(b.replace('-', ''), seq2)
        self.assertEqual(len(a), len(b))
        score = sum(gap if '-' in (x,y) else match if x == y else mismatch for x,y in zip(a,b))
        self.assertEqual(score, matrix.iloc[-1,-1])
        return score

    def test_example(self):
        self.assertEqual(self.check_alignment('TCTGCA','TACAGA'), -1)

    def test_unequal_lengths(self):
        self.assertEqual(self.check_alignment('ACG','AG'), 0)
        self.assertEqual(self.check_alignment('AG','ACG'), 0)

    def test_custom_scores(self):
        self.assertEqual(self.check_alignment('ACG','AG',3,-2,-4), 2)

    def test_empty_sequence(self):
        self.assertEqual(self.check_alignment('','AC'), -4)
        self.assertEqual(self.check_alignment('AC',''), -4)

    def test_sequence_mismatch(self):
        with patch('nw_align.alignment.display'):
            matrix = fill_matrix('AC','AG')
        with self.assertRaises(ValueError):
            traceback('AT','AG',matrix)

    def test_noninteger_scores(self):
        with self.assertRaises(ValueError):
            fill_matrix('A','A',match=1.5)

if __name__ == '__main__':
    unittest.main()
