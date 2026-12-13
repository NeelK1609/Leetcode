# LeetCode 136: Single Number

## Problem

You are given a list of integers where every value shows up exactly
twice, except for one value that shows up only once. Find that lone
value. The list is never empty, and a linear-time, constant-extra-space
solution exists.

## Approach

XOR every number together into a single accumulator. XOR has two handy
properties: a number XORed with itself is 0, and a number XORed with 0
is itself. So each pair of duplicates cancels out, and the only value
left in the accumulator at the end is the one that appeared once.

## Complexity

- Time: O(n) — a single pass over the list.
- Space: O(1) — only one accumulator variable, no matter the input size.
