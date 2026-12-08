# 🧩 LeetCode Practice & Pattern Playbook

![LeetCode Sync](https://img.shields.io/badge/LeetCode-Auto--Sync-orange?style=flat-square&logo=leetcode)
![Language](https://img.shields.io/badge/Language-Python%20%7C%20C%2B%2B%20%7C%20Java-blue?style=flat-square)
![Progress](https://img.shields.io/badge/Problems%20Solved-000%2F150-brightgreen?style=flat-square)

> A structured collection of LeetCode solutions organized by core algorithmic patterns, categorized for targeted technical interview preparation. Automatic sync powered by **LeetHub v2**.

---

## 📊 Progress Dashboard

| Difficulty | Solved | Target | Status |
| :--- | :---: | :---: | :---: |
| 🟩 **Easy** | 32 | 40 | `░░░░░░░░░░` 20% |
| 🟨 **Medium** | 45 | 90 | `░░░░░░░░░░` 12% |
| 🟥 **Hard** | 10 | 20 | `░░░░░░░░░░` 10% |
| **Total** | **87** | **150** | **61% Complete** |

---

## 🎯 Solutions by Algorithmic Pattern

### 1. Arrays & Hashing

| # | Problem | Difficulty | Solution | Time | Space | Core Concept |
| :-: | :--- | :-: | :-: | :-: | :-: | :--- |
| 0001 | [Two Sum](https://leetcode.com/problems/two-sum/) | 🟩 Easy | [Python](./01-arrays-and-hashing/0001-two-sum/solution.py) | $O(N)$ | $O(N)$ | Hash Map lookup |
| 0217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | 🟩 Easy | [Python](./01-arrays-and-hashing/0217-contains-duplicate/solution.py) | $O(N)$ | $O(N)$ | Hash Set insertion |
| 0049 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | 🟨 Medium | [Python](./01-arrays-and-hashing/0049-group-anagrams/solution.py) | $O(N \cdot K)$ | $O(N \cdot K)$ | Frequency map key |

### 2. Two Pointers

| # | Problem | Difficulty | Solution | Time | Space | Core Concept |
| :-: | :--- | :-: | :-: | :-: | :-: | :--- |
| 0125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | 🟩 Easy | [Python](./02-two-pointers/0125-valid-palindrome/solution.py) | $O(N)$ | $O(1)$ | Opposite ends convergence |
| 0015 | [3Sum](https://leetcode.com/problems/3sum/) | 🟨 Medium | [Python](./02-two-pointers/0015-3sum/solution.py) | $O(N^2)$ | $O(1)$ | Sort + 2-pointer sweep |

### 3. Sliding Window

| # | Problem | Difficulty | Solution | Time | Space | Core Concept |
| :-: | :--- | :-: | :-: | :-: | :-: | :--- |
| 0121 | [Best Time to Buy & Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | 🟩 Easy | [Python](./03-sliding-window/0121-best-time-to-buy-and-sell-stock/solution.py) | $O(N)$ | $O(1)$ | Track min price & max profit |
| 0003 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | 🟨 Medium | [Python](./03-sliding-window/0003-longest-substring-without-repeating-characters/solution.py) | $O(N)$ | $O(N)$ | Dynamic window + Set |

### 4. Trees & Graphs

| # | Problem | Difficulty | Solution | Time | Space | Core Concept |
| :-: | :--- | :-: | :-: | :-: | :-: | :--- |
| 0226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | 🟩 Easy | [Python](./04-trees-and-graphs/0226-invert-binary-tree/solution.py) | $O(N)$ | $O(H)$ | Recursive DFS |
| 0200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | 🟨 Medium | [Python](./04-trees-and-graphs/0200-number-of-islands/solution.py) | $O(M \cdot N)$ | $O(M \cdot N)$ | Grid BFS / DFS traversal |

---

## 🛠️ Repository Organization

```text
.
├── 01-arrays-and-hashing/
│   └── 0001-two-sum/
│       ├── README.md        <-- Generated description & performance details
│       └── solution.py      <-- Clean solution
├── 02-two-pointers/
├── 03-sliding-window/
└── README.md                <-- Master index (This file)

<!---LeetCode Topics Start-->
# LeetCode Topics
## Array
|  |
| ------- |
| [0018-4sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0018-4sum) |
| [0027-remove-element](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0027-remove-element) |
| [0031-next-permutation](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0031-next-permutation) |
| [0033-search-in-rotated-sorted-array](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0033-search-in-rotated-sorted-array) |
| [0034-find-first-and-last-position-of-element-in-sorted-array](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0034-find-first-and-last-position-of-element-in-sorted-array) |
| [0035-search-insert-position](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0035-search-insert-position) |
| [0036-valid-sudoku](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0036-valid-sudoku) |
| [0039-combination-sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0039-combination-sum) |
| [0040-combination-sum-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0040-combination-sum-ii) |
| [0041-first-missing-positive](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0041-first-missing-positive) |
| [0042-trapping-rain-water](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0042-trapping-rain-water) |
| [0045-jump-game-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0045-jump-game-ii) |
| [0046-permutations](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0046-permutations) |
| [0047-permutations-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0047-permutations-ii) |
| [0048-rotate-image](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0048-rotate-image) |
| [0049-group-anagrams](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0049-group-anagrams) |
| [0051-n-queens](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0051-n-queens) |
| [0053-maximum-subarray](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0053-maximum-subarray) |
| [0054-spiral-matrix](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0054-spiral-matrix) |
| [0055-jump-game](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0055-jump-game) |
| [0056-merge-intervals](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0056-merge-intervals) |
| [0057-insert-interval](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0057-insert-interval) |
| [0059-spiral-matrix-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0059-spiral-matrix-ii) |
| [0063-unique-paths-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0063-unique-paths-ii) |
| [0064-minimum-path-sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0064-minimum-path-sum) |
| [0066-plus-one](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0066-plus-one) |
| [0068-text-justification](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0068-text-justification) |
| [0073-set-matrix-zeroes](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0073-set-matrix-zeroes) |
| [0074-search-a-2d-matrix](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0074-search-a-2d-matrix) |
| [0075-sort-colors](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0075-sort-colors) |
| [0078-subsets](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0078-subsets) |
| [0079-word-search](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0079-word-search) |
| [0080-remove-duplicates-from-sorted-array-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0080-remove-duplicates-from-sorted-array-ii) |
| [0081-search-in-rotated-sorted-array-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0081-search-in-rotated-sorted-array-ii) |
| [0084-largest-rectangle-in-histogram](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0084-largest-rectangle-in-histogram) |
| [0085-maximal-rectangle](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0085-maximal-rectangle) |
| [0088-merge-sorted-array](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0088-merge-sorted-array) |
| [0090-subsets-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0090-subsets-ii) |
| [0105-construct-binary-tree-from-preorder-and-inorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0105-construct-binary-tree-from-preorder-and-inorder-traversal) |
| [0106-construct-binary-tree-from-inorder-and-postorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0106-construct-binary-tree-from-inorder-and-postorder-traversal) |
| [0108-convert-sorted-array-to-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0108-convert-sorted-array-to-binary-search-tree) |
| [0118-pascals-triangle](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0118-pascals-triangle) |
| [0119-pascals-triangle-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0119-pascals-triangle-ii) |
| [0120-triangle](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0120-triangle) |
| [0121-best-time-to-buy-and-sell-stock](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0121-best-time-to-buy-and-sell-stock) |
| [0122-best-time-to-buy-and-sell-stock-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0122-best-time-to-buy-and-sell-stock-ii) |
| [0123-best-time-to-buy-and-sell-stock-iii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0123-best-time-to-buy-and-sell-stock-iii) |
| [0128-longest-consecutive-sequence](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0128-longest-consecutive-sequence) |
| [0130-surrounded-regions](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0130-surrounded-regions) |
| [0134-gas-station](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0134-gas-station) |
| [0135-candy](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0135-candy) |
| [0136-single-number](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0136-single-number) |
| [0137-single-number-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0137-single-number-ii) |
| [0139-word-break](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0139-word-break) |
| [0140-word-break-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0140-word-break-ii) |
| [0149-max-points-on-a-line](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0149-max-points-on-a-line) |
| [0150-evaluate-reverse-polish-notation](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0150-evaluate-reverse-polish-notation) |
| [0152-maximum-product-subarray](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0152-maximum-product-subarray) |
| [0153-find-minimum-in-rotated-sorted-array](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0153-find-minimum-in-rotated-sorted-array) |
| [0154-find-minimum-in-rotated-sorted-array-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0154-find-minimum-in-rotated-sorted-array-ii) |
| [0162-find-peak-element](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0162-find-peak-element) |
| [0167-two-sum-ii-input-array-is-sorted](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0167-two-sum-ii-input-array-is-sorted) |
| [0169-majority-element](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0169-majority-element) |
| [0174-dungeon-game](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0174-dungeon-game) |
| [0179-largest-number](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0179-largest-number) |
## Two Pointers
|  |
| ------- |
| [0018-4sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0018-4sum) |
| [0019-remove-nth-node-from-end-of-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0019-remove-nth-node-from-end-of-list) |
| [0027-remove-element](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0027-remove-element) |
| [0028-find-the-index-of-the-first-occurrence-in-a-string](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0028-find-the-index-of-the-first-occurrence-in-a-string) |
| [0031-next-permutation](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0031-next-permutation) |
| [0042-trapping-rain-water](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0042-trapping-rain-water) |
| [0061-rotate-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0061-rotate-list) |
| [0075-sort-colors](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0075-sort-colors) |
| [0080-remove-duplicates-from-sorted-array-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0080-remove-duplicates-from-sorted-array-ii) |
| [0082-remove-duplicates-from-sorted-list-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0082-remove-duplicates-from-sorted-list-ii) |
| [0086-partition-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0086-partition-list) |
| [0088-merge-sorted-array](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0088-merge-sorted-array) |
| [0141-linked-list-cycle](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0141-linked-list-cycle) |
| [0142-linked-list-cycle-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0142-linked-list-cycle-ii) |
| [0143-reorder-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0143-reorder-list) |
| [0148-sort-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0148-sort-list) |
| [0151-reverse-words-in-a-string](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0151-reverse-words-in-a-string) |
| [0160-intersection-of-two-linked-lists](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0160-intersection-of-two-linked-lists) |
| [0165-compare-version-numbers](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0165-compare-version-numbers) |
| [0167-two-sum-ii-input-array-is-sorted](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0167-two-sum-ii-input-array-is-sorted) |
## Sorting
|  |
| ------- |
| [0018-4sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0018-4sum) |
| [0047-permutations-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0047-permutations-ii) |
| [0049-group-anagrams](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0049-group-anagrams) |
| [0056-merge-intervals](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0056-merge-intervals) |
| [0075-sort-colors](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0075-sort-colors) |
| [0088-merge-sorted-array](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0088-merge-sorted-array) |
| [0147-insertion-sort-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0147-insertion-sort-list) |
| [0148-sort-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0148-sort-list) |
| [0169-majority-element](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0169-majority-element) |
| [0179-largest-number](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0179-largest-number) |
## Hash Table
|  |
| ------- |
| [0017-letter-combinations-of-a-phone-number](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0017-letter-combinations-of-a-phone-number) |
| [0030-substring-with-concatenation-of-all-words](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0030-substring-with-concatenation-of-all-words) |
| [0036-valid-sudoku](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0036-valid-sudoku) |
| [0041-first-missing-positive](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0041-first-missing-positive) |
| [0049-group-anagrams](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0049-group-anagrams) |
| [0073-set-matrix-zeroes](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0073-set-matrix-zeroes) |
| [0076-minimum-window-substring](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0076-minimum-window-substring) |
| [0105-construct-binary-tree-from-preorder-and-inorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0105-construct-binary-tree-from-preorder-and-inorder-traversal) |
| [0106-construct-binary-tree-from-inorder-and-postorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0106-construct-binary-tree-from-inorder-and-postorder-traversal) |
| [0126-word-ladder-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0126-word-ladder-ii) |
| [0127-word-ladder](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0127-word-ladder) |
| [0128-longest-consecutive-sequence](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0128-longest-consecutive-sequence) |
| [0133-clone-graph](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0133-clone-graph) |
| [0138-copy-list-with-random-pointer](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0138-copy-list-with-random-pointer) |
| [0139-word-break](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0139-word-break) |
| [0140-word-break-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0140-word-break-ii) |
| [0141-linked-list-cycle](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0141-linked-list-cycle) |
| [0142-linked-list-cycle-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0142-linked-list-cycle-ii) |
| [0146-lru-cache](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0146-lru-cache) |
| [0149-max-points-on-a-line](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0149-max-points-on-a-line) |
| [0160-intersection-of-two-linked-lists](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0160-intersection-of-two-linked-lists) |
| [0166-fraction-to-recurring-decimal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0166-fraction-to-recurring-decimal) |
| [0169-majority-element](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0169-majority-element) |
## String
|  |
| ------- |
| [0017-letter-combinations-of-a-phone-number](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0017-letter-combinations-of-a-phone-number) |
| [0020-valid-parentheses](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0020-valid-parentheses) |
| [0022-generate-parentheses](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0022-generate-parentheses) |
| [0028-find-the-index-of-the-first-occurrence-in-a-string](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0028-find-the-index-of-the-first-occurrence-in-a-string) |
| [0030-substring-with-concatenation-of-all-words](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0030-substring-with-concatenation-of-all-words) |
| [0032-longest-valid-parentheses](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0032-longest-valid-parentheses) |
| [0038-count-and-say](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0038-count-and-say) |
| [0043-multiply-strings](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0043-multiply-strings) |
| [0044-wildcard-matching](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0044-wildcard-matching) |
| [0049-group-anagrams](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0049-group-anagrams) |
| [0058-length-of-last-word](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0058-length-of-last-word) |
| [0065-valid-number](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0065-valid-number) |
| [0068-text-justification](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0068-text-justification) |
| [0071-simplify-path](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0071-simplify-path) |
| [0072-edit-distance](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0072-edit-distance) |
| [0076-minimum-window-substring](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0076-minimum-window-substring) |
| [0079-word-search](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0079-word-search) |
| [0087-scramble-string](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0087-scramble-string) |
| [0091-decode-ways](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0091-decode-ways) |
| [0093-restore-ip-addresses](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0093-restore-ip-addresses) |
| [0097-interleaving-string](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0097-interleaving-string) |
| [0115-distinct-subsequences](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0115-distinct-subsequences) |
| [0126-word-ladder-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0126-word-ladder-ii) |
| [0127-word-ladder](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0127-word-ladder) |
| [0131-palindrome-partitioning](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0131-palindrome-partitioning) |
| [0132-palindrome-partitioning-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0132-palindrome-partitioning-ii) |
| [0139-word-break](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0139-word-break) |
| [0140-word-break-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0140-word-break-ii) |
| [0151-reverse-words-in-a-string](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0151-reverse-words-in-a-string) |
| [0165-compare-version-numbers](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0165-compare-version-numbers) |
| [0166-fraction-to-recurring-decimal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0166-fraction-to-recurring-decimal) |
| [0179-largest-number](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0179-largest-number) |
## Backtracking
|  |
| ------- |
| [0017-letter-combinations-of-a-phone-number](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0017-letter-combinations-of-a-phone-number) |
| [0022-generate-parentheses](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0022-generate-parentheses) |
| [0039-combination-sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0039-combination-sum) |
| [0040-combination-sum-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0040-combination-sum-ii) |
| [0046-permutations](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0046-permutations) |
| [0047-permutations-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0047-permutations-ii) |
| [0051-n-queens](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0051-n-queens) |
| [0052-n-queens-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0052-n-queens-ii) |
| [0078-subsets](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0078-subsets) |
| [0079-word-search](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0079-word-search) |
| [0089-gray-code](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0089-gray-code) |
| [0090-subsets-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0090-subsets-ii) |
| [0093-restore-ip-addresses](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0093-restore-ip-addresses) |
| [0095-unique-binary-search-trees-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0095-unique-binary-search-trees-ii) |
| [0113-path-sum-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0113-path-sum-ii) |
| [0126-word-ladder-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0126-word-ladder-ii) |
| [0131-palindrome-partitioning](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0131-palindrome-partitioning) |
| [0140-word-break-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0140-word-break-ii) |
## Linked List
|  |
| ------- |
| [0019-remove-nth-node-from-end-of-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0019-remove-nth-node-from-end-of-list) |
| [0021-merge-two-sorted-lists](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0021-merge-two-sorted-lists) |
| [0023-merge-k-sorted-lists](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0023-merge-k-sorted-lists) |
| [0025-reverse-nodes-in-k-group](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0025-reverse-nodes-in-k-group) |
| [0061-rotate-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0061-rotate-list) |
| [0082-remove-duplicates-from-sorted-list-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0082-remove-duplicates-from-sorted-list-ii) |
| [0083-remove-duplicates-from-sorted-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0083-remove-duplicates-from-sorted-list) |
| [0086-partition-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0086-partition-list) |
| [0092-reverse-linked-list-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0092-reverse-linked-list-ii) |
| [0109-convert-sorted-list-to-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0109-convert-sorted-list-to-binary-search-tree) |
| [0114-flatten-binary-tree-to-linked-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0114-flatten-binary-tree-to-linked-list) |
| [0116-populating-next-right-pointers-in-each-node](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0116-populating-next-right-pointers-in-each-node) |
| [0117-populating-next-right-pointers-in-each-node-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0117-populating-next-right-pointers-in-each-node-ii) |
| [0138-copy-list-with-random-pointer](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0138-copy-list-with-random-pointer) |
| [0141-linked-list-cycle](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0141-linked-list-cycle) |
| [0142-linked-list-cycle-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0142-linked-list-cycle-ii) |
| [0143-reorder-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0143-reorder-list) |
| [0146-lru-cache](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0146-lru-cache) |
| [0147-insertion-sort-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0147-insertion-sort-list) |
| [0148-sort-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0148-sort-list) |
| [0160-intersection-of-two-linked-lists](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0160-intersection-of-two-linked-lists) |
## Stack
|  |
| ------- |
| [0020-valid-parentheses](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0020-valid-parentheses) |
| [0032-longest-valid-parentheses](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0032-longest-valid-parentheses) |
| [0042-trapping-rain-water](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0042-trapping-rain-water) |
| [0071-simplify-path](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0071-simplify-path) |
| [0084-largest-rectangle-in-histogram](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0084-largest-rectangle-in-histogram) |
| [0085-maximal-rectangle](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0085-maximal-rectangle) |
| [0094-binary-tree-inorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0094-binary-tree-inorder-traversal) |
| [0114-flatten-binary-tree-to-linked-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0114-flatten-binary-tree-to-linked-list) |
| [0143-reorder-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0143-reorder-list) |
| [0144-binary-tree-preorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0144-binary-tree-preorder-traversal) |
| [0145-binary-tree-postorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0145-binary-tree-postorder-traversal) |
| [0150-evaluate-reverse-polish-notation](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0150-evaluate-reverse-polish-notation) |
| [0155-min-stack](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0155-min-stack) |
## Bracket Sequences
|  |
| ------- |
| [0020-valid-parentheses](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0020-valid-parentheses) |
| [0022-generate-parentheses](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0022-generate-parentheses) |
| [0032-longest-valid-parentheses](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0032-longest-valid-parentheses) |
## Recursion
|  |
| ------- |
| [0021-merge-two-sorted-lists](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0021-merge-two-sorted-lists) |
| [0025-reverse-nodes-in-k-group](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0025-reverse-nodes-in-k-group) |
| [0044-wildcard-matching](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0044-wildcard-matching) |
| [0050-powx-n](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0050-powx-n) |
| [0060-permutation-sequence](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0060-permutation-sequence) |
| [0143-reorder-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0143-reorder-list) |
## Dynamic Programming
|  |
| ------- |
| [0022-generate-parentheses](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0022-generate-parentheses) |
| [0032-longest-valid-parentheses](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0032-longest-valid-parentheses) |
| [0042-trapping-rain-water](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0042-trapping-rain-water) |
| [0044-wildcard-matching](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0044-wildcard-matching) |
| [0045-jump-game-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0045-jump-game-ii) |
| [0053-maximum-subarray](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0053-maximum-subarray) |
| [0055-jump-game](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0055-jump-game) |
| [0062-unique-paths](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0062-unique-paths) |
| [0063-unique-paths-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0063-unique-paths-ii) |
| [0064-minimum-path-sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0064-minimum-path-sum) |
| [0070-climbing-stairs](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0070-climbing-stairs) |
| [0072-edit-distance](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0072-edit-distance) |
| [0085-maximal-rectangle](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0085-maximal-rectangle) |
| [0087-scramble-string](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0087-scramble-string) |
| [0091-decode-ways](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0091-decode-ways) |
| [0095-unique-binary-search-trees-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0095-unique-binary-search-trees-ii) |
| [0096-unique-binary-search-trees](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0096-unique-binary-search-trees) |
| [0097-interleaving-string](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0097-interleaving-string) |
| [0115-distinct-subsequences](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0115-distinct-subsequences) |
| [0118-pascals-triangle](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0118-pascals-triangle) |
| [0119-pascals-triangle-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0119-pascals-triangle-ii) |
| [0120-triangle](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0120-triangle) |
| [0121-best-time-to-buy-and-sell-stock](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0121-best-time-to-buy-and-sell-stock) |
| [0122-best-time-to-buy-and-sell-stock-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0122-best-time-to-buy-and-sell-stock-ii) |
| [0123-best-time-to-buy-and-sell-stock-iii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0123-best-time-to-buy-and-sell-stock-iii) |
| [0124-binary-tree-maximum-path-sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0124-binary-tree-maximum-path-sum) |
| [0131-palindrome-partitioning](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0131-palindrome-partitioning) |
| [0132-palindrome-partitioning-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0132-palindrome-partitioning-ii) |
| [0139-word-break](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0139-word-break) |
| [0140-word-break-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0140-word-break-ii) |
| [0152-maximum-product-subarray](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0152-maximum-product-subarray) |
| [0174-dungeon-game](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0174-dungeon-game) |
## Divide and Conquer
|  |
| ------- |
| [0023-merge-k-sorted-lists](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0023-merge-k-sorted-lists) |
| [0053-maximum-subarray](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0053-maximum-subarray) |
| [0105-construct-binary-tree-from-preorder-and-inorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0105-construct-binary-tree-from-preorder-and-inorder-traversal) |
| [0106-construct-binary-tree-from-inorder-and-postorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0106-construct-binary-tree-from-inorder-and-postorder-traversal) |
| [0108-convert-sorted-array-to-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0108-convert-sorted-array-to-binary-search-tree) |
| [0109-convert-sorted-list-to-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0109-convert-sorted-list-to-binary-search-tree) |
| [0148-sort-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0148-sort-list) |
| [0169-majority-element](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0169-majority-element) |
## Heap (Priority Queue)
|  |
| ------- |
| [0023-merge-k-sorted-lists](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0023-merge-k-sorted-lists) |
## Merge Sort
|  |
| ------- |
| [0023-merge-k-sorted-lists](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0023-merge-k-sorted-lists) |
| [0148-sort-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0148-sort-list) |
## Tournament Sort
|  |
| ------- |
| [0023-merge-k-sorted-lists](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0023-merge-k-sorted-lists) |
## String Matching
|  |
| ------- |
| [0028-find-the-index-of-the-first-occurrence-in-a-string](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0028-find-the-index-of-the-first-occurrence-in-a-string) |
## Z Algorithm
|  |
| ------- |
| [0028-find-the-index-of-the-first-occurrence-in-a-string](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0028-find-the-index-of-the-first-occurrence-in-a-string) |
## Knuth–Morris–Pratt Algorithm
|  |
| ------- |
| [0028-find-the-index-of-the-first-occurrence-in-a-string](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0028-find-the-index-of-the-first-occurrence-in-a-string) |
## Boyer–Moore String-Search Algorithm
|  |
| ------- |
| [0028-find-the-index-of-the-first-occurrence-in-a-string](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0028-find-the-index-of-the-first-occurrence-in-a-string) |
## Math
|  |
| ------- |
| [0029-divide-two-integers](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0029-divide-two-integers) |
| [0043-multiply-strings](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0043-multiply-strings) |
| [0048-rotate-image](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0048-rotate-image) |
| [0050-powx-n](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0050-powx-n) |
| [0060-permutation-sequence](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0060-permutation-sequence) |
| [0062-unique-paths](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0062-unique-paths) |
| [0066-plus-one](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0066-plus-one) |
| [0070-climbing-stairs](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0070-climbing-stairs) |
| [0089-gray-code](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0089-gray-code) |
| [0096-unique-binary-search-trees](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0096-unique-binary-search-trees) |
| [0149-max-points-on-a-line](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0149-max-points-on-a-line) |
| [0150-evaluate-reverse-polish-notation](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0150-evaluate-reverse-polish-notation) |
| [0166-fraction-to-recurring-decimal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0166-fraction-to-recurring-decimal) |
## Bit Manipulation
|  |
| ------- |
| [0029-divide-two-integers](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0029-divide-two-integers) |
| [0078-subsets](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0078-subsets) |
| [0089-gray-code](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0089-gray-code) |
| [0090-subsets-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0090-subsets-ii) |
| [0136-single-number](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0136-single-number) |
| [0137-single-number-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0137-single-number-ii) |
## Sliding Window
|  |
| ------- |
| [0030-substring-with-concatenation-of-all-words](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0030-substring-with-concatenation-of-all-words) |
| [0076-minimum-window-substring](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0076-minimum-window-substring) |
## Binary Search
|  |
| ------- |
| [0033-search-in-rotated-sorted-array](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0033-search-in-rotated-sorted-array) |
| [0034-find-first-and-last-position-of-element-in-sorted-array](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0034-find-first-and-last-position-of-element-in-sorted-array) |
| [0035-search-insert-position](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0035-search-insert-position) |
| [0074-search-a-2d-matrix](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0074-search-a-2d-matrix) |
| [0081-search-in-rotated-sorted-array-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0081-search-in-rotated-sorted-array-ii) |
| [0153-find-minimum-in-rotated-sorted-array](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0153-find-minimum-in-rotated-sorted-array) |
| [0154-find-minimum-in-rotated-sorted-array-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0154-find-minimum-in-rotated-sorted-array-ii) |
| [0162-find-peak-element](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0162-find-peak-element) |
| [0167-two-sum-ii-input-array-is-sorted](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0167-two-sum-ii-input-array-is-sorted) |
## Matrix
|  |
| ------- |
| [0036-valid-sudoku](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0036-valid-sudoku) |
| [0048-rotate-image](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0048-rotate-image) |
| [0054-spiral-matrix](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0054-spiral-matrix) |
| [0059-spiral-matrix-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0059-spiral-matrix-ii) |
| [0063-unique-paths-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0063-unique-paths-ii) |
| [0064-minimum-path-sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0064-minimum-path-sum) |
| [0073-set-matrix-zeroes](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0073-set-matrix-zeroes) |
| [0074-search-a-2d-matrix](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0074-search-a-2d-matrix) |
| [0079-word-search](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0079-word-search) |
| [0085-maximal-rectangle](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0085-maximal-rectangle) |
| [0130-surrounded-regions](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0130-surrounded-regions) |
| [0174-dungeon-game](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0174-dungeon-game) |
## Monotonic Stack
|  |
| ------- |
| [0042-trapping-rain-water](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0042-trapping-rain-water) |
| [0084-largest-rectangle-in-histogram](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0084-largest-rectangle-in-histogram) |
| [0085-maximal-rectangle](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0085-maximal-rectangle) |
## Simulation
|  |
| ------- |
| [0043-multiply-strings](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0043-multiply-strings) |
| [0054-spiral-matrix](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0054-spiral-matrix) |
| [0059-spiral-matrix-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0059-spiral-matrix-ii) |
| [0068-text-justification](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0068-text-justification) |
## Greedy
|  |
| ------- |
| [0044-wildcard-matching](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0044-wildcard-matching) |
| [0045-jump-game-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0045-jump-game-ii) |
| [0055-jump-game](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0055-jump-game) |
| [0122-best-time-to-buy-and-sell-stock-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0122-best-time-to-buy-and-sell-stock-ii) |
| [0134-gas-station](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0134-gas-station) |
| [0135-candy](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0135-candy) |
| [0179-largest-number](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0179-largest-number) |
## Algorithm X
|  |
| ------- |
| [0051-n-queens](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0051-n-queens) |
| [0052-n-queens-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0052-n-queens-ii) |
## Quicksort
|  |
| ------- |
| [0056-merge-intervals](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0056-merge-intervals) |
| [0075-sort-colors](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0075-sort-colors) |
## Combinatorics
|  |
| ------- |
| [0062-unique-paths](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0062-unique-paths) |
## Memoization
|  |
| ------- |
| [0070-climbing-stairs](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0070-climbing-stairs) |
| [0139-word-break](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0139-word-break) |
| [0140-word-break-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0140-word-break-ii) |
## Bubble Sort
|  |
| ------- |
| [0075-sort-colors](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0075-sort-colors) |
## Depth-First Search
|  |
| ------- |
| [0079-word-search](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0079-word-search) |
| [0094-binary-tree-inorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0094-binary-tree-inorder-traversal) |
| [0098-validate-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0098-validate-binary-search-tree) |
| [0099-recover-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0099-recover-binary-search-tree) |
| [0100-same-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0100-same-tree) |
| [0101-symmetric-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0101-symmetric-tree) |
| [0104-maximum-depth-of-binary-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0104-maximum-depth-of-binary-tree) |
| [0110-balanced-binary-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0110-balanced-binary-tree) |
| [0111-minimum-depth-of-binary-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0111-minimum-depth-of-binary-tree) |
| [0112-path-sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0112-path-sum) |
| [0113-path-sum-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0113-path-sum-ii) |
| [0114-flatten-binary-tree-to-linked-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0114-flatten-binary-tree-to-linked-list) |
| [0116-populating-next-right-pointers-in-each-node](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0116-populating-next-right-pointers-in-each-node) |
| [0117-populating-next-right-pointers-in-each-node-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0117-populating-next-right-pointers-in-each-node-ii) |
| [0124-binary-tree-maximum-path-sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0124-binary-tree-maximum-path-sum) |
| [0129-sum-root-to-leaf-numbers](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0129-sum-root-to-leaf-numbers) |
| [0130-surrounded-regions](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0130-surrounded-regions) |
| [0133-clone-graph](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0133-clone-graph) |
| [0144-binary-tree-preorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0144-binary-tree-preorder-traversal) |
| [0145-binary-tree-postorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0145-binary-tree-postorder-traversal) |
## Range Minimum/Maximum Query
|  |
| ------- |
| [0084-largest-rectangle-in-histogram](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0084-largest-rectangle-in-histogram) |
## Tree
|  |
| ------- |
| [0094-binary-tree-inorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0094-binary-tree-inorder-traversal) |
| [0095-unique-binary-search-trees-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0095-unique-binary-search-trees-ii) |
| [0096-unique-binary-search-trees](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0096-unique-binary-search-trees) |
| [0098-validate-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0098-validate-binary-search-tree) |
| [0099-recover-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0099-recover-binary-search-tree) |
| [0100-same-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0100-same-tree) |
| [0101-symmetric-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0101-symmetric-tree) |
| [0102-binary-tree-level-order-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0102-binary-tree-level-order-traversal) |
| [0103-binary-tree-zigzag-level-order-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0103-binary-tree-zigzag-level-order-traversal) |
| [0104-maximum-depth-of-binary-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0104-maximum-depth-of-binary-tree) |
| [0105-construct-binary-tree-from-preorder-and-inorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0105-construct-binary-tree-from-preorder-and-inorder-traversal) |
| [0106-construct-binary-tree-from-inorder-and-postorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0106-construct-binary-tree-from-inorder-and-postorder-traversal) |
| [0107-binary-tree-level-order-traversal-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0107-binary-tree-level-order-traversal-ii) |
| [0108-convert-sorted-array-to-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0108-convert-sorted-array-to-binary-search-tree) |
| [0109-convert-sorted-list-to-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0109-convert-sorted-list-to-binary-search-tree) |
| [0110-balanced-binary-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0110-balanced-binary-tree) |
| [0111-minimum-depth-of-binary-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0111-minimum-depth-of-binary-tree) |
| [0112-path-sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0112-path-sum) |
| [0113-path-sum-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0113-path-sum-ii) |
| [0114-flatten-binary-tree-to-linked-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0114-flatten-binary-tree-to-linked-list) |
| [0116-populating-next-right-pointers-in-each-node](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0116-populating-next-right-pointers-in-each-node) |
| [0117-populating-next-right-pointers-in-each-node-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0117-populating-next-right-pointers-in-each-node-ii) |
| [0124-binary-tree-maximum-path-sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0124-binary-tree-maximum-path-sum) |
| [0129-sum-root-to-leaf-numbers](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0129-sum-root-to-leaf-numbers) |
| [0144-binary-tree-preorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0144-binary-tree-preorder-traversal) |
| [0145-binary-tree-postorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0145-binary-tree-postorder-traversal) |
## Binary Tree
|  |
| ------- |
| [0094-binary-tree-inorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0094-binary-tree-inorder-traversal) |
| [0095-unique-binary-search-trees-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0095-unique-binary-search-trees-ii) |
| [0096-unique-binary-search-trees](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0096-unique-binary-search-trees) |
| [0098-validate-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0098-validate-binary-search-tree) |
| [0099-recover-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0099-recover-binary-search-tree) |
| [0100-same-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0100-same-tree) |
| [0101-symmetric-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0101-symmetric-tree) |
| [0102-binary-tree-level-order-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0102-binary-tree-level-order-traversal) |
| [0103-binary-tree-zigzag-level-order-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0103-binary-tree-zigzag-level-order-traversal) |
| [0104-maximum-depth-of-binary-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0104-maximum-depth-of-binary-tree) |
| [0105-construct-binary-tree-from-preorder-and-inorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0105-construct-binary-tree-from-preorder-and-inorder-traversal) |
| [0106-construct-binary-tree-from-inorder-and-postorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0106-construct-binary-tree-from-inorder-and-postorder-traversal) |
| [0107-binary-tree-level-order-traversal-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0107-binary-tree-level-order-traversal-ii) |
| [0108-convert-sorted-array-to-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0108-convert-sorted-array-to-binary-search-tree) |
| [0109-convert-sorted-list-to-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0109-convert-sorted-list-to-binary-search-tree) |
| [0110-balanced-binary-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0110-balanced-binary-tree) |
| [0111-minimum-depth-of-binary-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0111-minimum-depth-of-binary-tree) |
| [0112-path-sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0112-path-sum) |
| [0113-path-sum-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0113-path-sum-ii) |
| [0114-flatten-binary-tree-to-linked-list](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0114-flatten-binary-tree-to-linked-list) |
| [0116-populating-next-right-pointers-in-each-node](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0116-populating-next-right-pointers-in-each-node) |
| [0117-populating-next-right-pointers-in-each-node-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0117-populating-next-right-pointers-in-each-node-ii) |
| [0124-binary-tree-maximum-path-sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0124-binary-tree-maximum-path-sum) |
| [0129-sum-root-to-leaf-numbers](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0129-sum-root-to-leaf-numbers) |
| [0144-binary-tree-preorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0144-binary-tree-preorder-traversal) |
| [0145-binary-tree-postorder-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0145-binary-tree-postorder-traversal) |
## Binary Search Tree
|  |
| ------- |
| [0095-unique-binary-search-trees-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0095-unique-binary-search-trees-ii) |
| [0096-unique-binary-search-trees](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0096-unique-binary-search-trees) |
| [0098-validate-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0098-validate-binary-search-tree) |
| [0099-recover-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0099-recover-binary-search-tree) |
| [0108-convert-sorted-array-to-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0108-convert-sorted-array-to-binary-search-tree) |
| [0109-convert-sorted-list-to-binary-search-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0109-convert-sorted-list-to-binary-search-tree) |
## Breadth-First Search
|  |
| ------- |
| [0100-same-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0100-same-tree) |
| [0101-symmetric-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0101-symmetric-tree) |
| [0102-binary-tree-level-order-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0102-binary-tree-level-order-traversal) |
| [0103-binary-tree-zigzag-level-order-traversal](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0103-binary-tree-zigzag-level-order-traversal) |
| [0104-maximum-depth-of-binary-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0104-maximum-depth-of-binary-tree) |
| [0107-binary-tree-level-order-traversal-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0107-binary-tree-level-order-traversal-ii) |
| [0111-minimum-depth-of-binary-tree](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0111-minimum-depth-of-binary-tree) |
| [0112-path-sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0112-path-sum) |
| [0116-populating-next-right-pointers-in-each-node](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0116-populating-next-right-pointers-in-each-node) |
| [0117-populating-next-right-pointers-in-each-node-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0117-populating-next-right-pointers-in-each-node-ii) |
| [0126-word-ladder-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0126-word-ladder-ii) |
| [0127-word-ladder](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0127-word-ladder) |
| [0130-surrounded-regions](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0130-surrounded-regions) |
| [0133-clone-graph](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0133-clone-graph) |
## Bidirectional Search
|  |
| ------- |
| [0126-word-ladder-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0126-word-ladder-ii) |
| [0127-word-ladder](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0127-word-ladder) |
## Union-Find
|  |
| ------- |
| [0128-longest-consecutive-sequence](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0128-longest-consecutive-sequence) |
| [0130-surrounded-regions](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0130-surrounded-regions) |
## Graph Theory
|  |
| ------- |
| [0133-clone-graph](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0133-clone-graph) |
## Trie
|  |
| ------- |
| [0139-word-break](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0139-word-break) |
| [0140-word-break-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0140-word-break-ii) |
## Brute-Force Search
|  |
| ------- |
| [0139-word-break](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0139-word-break) |
## Geometry
|  |
| ------- |
| [0149-max-points-on-a-line](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0149-max-points-on-a-line) |
## Euclidean Algorithm
|  |
| ------- |
| [0149-max-points-on-a-line](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0149-max-points-on-a-line) |
## Greatest Common Divisor
|  |
| ------- |
| [0149-max-points-on-a-line](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0149-max-points-on-a-line) |
## Floyd's Cycle Finding Algorithm
|  |
| ------- |
| [0141-linked-list-cycle](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0141-linked-list-cycle) |
| [0142-linked-list-cycle-ii](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0142-linked-list-cycle-ii) |
## DP on Trees
|  |
| ------- |
| [0124-binary-tree-maximum-path-sum](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0124-binary-tree-maximum-path-sum) |
## Design
|  |
| ------- |
| [0146-lru-cache](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0146-lru-cache) |
| [0155-min-stack](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0155-min-stack) |
## Doubly-Linked List
|  |
| ------- |
| [0146-lru-cache](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0146-lru-cache) |
## Counting
|  |
| ------- |
| [0169-majority-element](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0169-majority-element) |
## Boyer–Moore Majority Vote Algorithm
|  |
| ------- |
| [0169-majority-element](https://github.com/jkrishna3853-cmd/Leetcode-solutions/tree/master/0169-majority-element) |
<!---LeetCode Topics End-->
