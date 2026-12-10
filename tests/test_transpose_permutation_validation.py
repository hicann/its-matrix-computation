# Copyright (c) 2026 Southeast University.
# This program is free software, you can redistribute it and/or modify it under the terms and conditions of
# CANN Open Software License Agreement Version 2.0 (the "License").
# Please refer to the License for details. You may not use this file except in compliance with the License.
# THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND, EITHER EXPRESS OR IMPLIED,
# INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE.
# See LICENSE in the root of the software repository for the full text of the License.
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from operators import Concat, Transpose
from utils import Tensor, data_type_dict

DTYPE = data_type_dict["fp16"]


class TransposePermutationTests(unittest.TestCase):
    def test_positive_and_negative_permutations_preserve_size(self):
        for axes in ([1, 0], [-1, 0]):
            result = Transpose(DTYPE)(Tensor([2, 3]), axes)
            self.assertEqual(result.shape, [3, 2])
            self.assertEqual(result.size, 6)

    def test_repeated_and_aliased_axes_are_rejected(self):
        for axes in ([0, 0], [1, 1], [1, -1]):
            with self.assertRaises(ValueError):
                Transpose(DTYPE)(Tensor([2, 3]), axes)

    def test_wrong_length_and_out_of_range_are_rejected(self):
        for axes in ([0], [0, 1, 2], [0, 2], [0, -3]):
            with self.assertRaises(ValueError):
                Transpose(DTYPE)(Tensor([2, 3]), axes)

    def test_scalar_permutation(self):
        self.assertEqual(Transpose(DTYPE)(Tensor([]), []).shape, [])


if __name__ == "__main__":
    unittest.main()
