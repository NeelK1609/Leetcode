"""LeetCode 136: Single Number.

Given a non-empty list of integers where every element appears twice
except for one element that appears exactly once, find that single
element.

Approach: XOR all the numbers together. XORing a number with itself
cancels it out (x ^ x == 0), and XORing with 0 leaves a number unchanged,
so every duplicated value disappears and only the lone value remains.

Time complexity: O(n) — one pass over the list.
Space complexity: O(1) — only a single accumulator variable.
"""


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0
        for num in nums:
            result ^= num
        return result


if __name__ == "__main__":
    sol = Solution()
    assert sol.singleNumber([2, 2, 1]) == 1
    assert sol.singleNumber([4, 1, 2, 1, 2]) == 4
    assert sol.singleNumber([1]) == 1
    assert sol.singleNumber([0, 0, -3, 5, 5]) == -3
    assert sol.singleNumber([7, 7, 7, 7, 9]) == 9
    print("All checks passed.")
