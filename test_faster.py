import unittest
from itertools import product

from baseline import longest_cubic_subsequence as baseline_algorithm
from fasterAlgo import longest_cubic_subsequence as faster_algorithm


class TestFasterAlgorithm(unittest.TestCase):
    def check_valid_result(self, sequence, result):
        # check that the result contains three os the same  blocks
        self.assertEqual(len(result) % 3, 0)

        block_length = len(result) // 3
        block = result[:block_length]
        self.assertEqual(result, block * 3)

        # check that its characters appear in the input in order
        result_index = 0

        for character in sequence:
            if (
                result_index < len(result)
                and character == result[result_index]
            ):
                result_index += 1

        self.assertEqual(result_index, len(result))

    def test_known_answers(self):
        # input is paired with the expected answer length
        cases = [
            ("", 0),
            ("ab", 0),
            ("abc", 0),
            ("aaa", 3),
            ("aaaa", 3),
            ("abcabcabc", 9),
            ("abcabcgabc", 9),
            ("axbycabcabc", 9),
            ("aaabbbccc", 3),
            ("aaaaaabbbbbbcccccc", 6),
            ("abcdefghijklmnopqrstuvwx", 0),
            ("abcdefgh" * 3, 24),
            ("abc" * 20, 54),
        ]

        for sequence, expected_length in cases:
            with self.subTest(sequence=sequence):
                result = faster_algorithm(sequence)

                self.assertEqual(len(result), expected_length)
                self.check_valid_result(sequence, result)

    def test_against_baseline(self):
        # compre every string of a's and b's up to length 8
        for sequence_length in range(9):
            for characters in product("ab", repeat=sequence_length):
                sequence = "".join(characters)

                with self.subTest(sequence=sequence):
                    baseline_result = baseline_algorithm(sequence)
                    faster_result = faster_algorithm(sequence)

                   
                    self.assertEqual(
                        len(faster_result),
                        len(baseline_result),
                    )
                    self.check_valid_result(sequence, faster_result)


if __name__ == "__main__":
    unittest.main(verbosity=2)