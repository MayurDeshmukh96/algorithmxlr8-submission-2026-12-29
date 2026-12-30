<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Rotate Array

**Difficulty:** `Medium`

## Problem

Given an integer array nums, rotate the array to the right by k steps, where k is non-negative.

One step to the right moves every element one position to the right and moves the last element to the front. After k steps, the element at index i ends up at index (i + k) mod n, where n is the length of nums. Since rotating by n steps gives back the original array, only k mod n matters, and k may be larger than n. When k mod n is 0 the array does not change.

Follow up: try to come up with as many solutions as you can; there are at least three different ways to solve this problem. Could you do it in-place with O(1) extra space? One way is to reverse the whole array, then reverse the first k mod n elements, then reverse the rest.

Input format: the first line contains two integers n and k. The second line contains the n integers of nums, separated by spaces.

Output format: print the rotated array on one line, with elements separated by single spaces.

## Examples

### Example 1

**Input**
```
nums = [1,2,3,4,5,6,7], k = 3
```
**Output**
```
[5,6,7,1,2,3,4]
```

**Explanation:** Rotate 1 step to the right: [7,1,2,3,4,5,6]. Rotate 2 steps: [6,7,1,2,3,4,5]. Rotate 3 steps: [5,6,7,1,2,3,4].

### Example 2

**Input**
```
nums = [-1,-100,3,99], k = 2
```
**Output**
```
[3,99,-1,-100]
```

**Explanation:** Rotate 1 step to the right: [99,-1,-100,3]. Rotate 2 steps: [3,99,-1,-100].

### Example 3

**Input**
```
nums = [1,2], k = 3
```
**Output**
```
[2,1]
```

**Explanation:** k = 3 is larger than n = 2. Rotating 3 steps is the same as rotating 3 mod 2 = 1 step, which gives [2,1].

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/rotate-array).