Revature Online Assessment – Practice Set 1
10 Coding Questions
Easy to Medium
1. Find the Second Largest Element
Scenario: A company stores employee performance scores in an array. Find the second-largest distinct score without sorting the array.
Input:
[12, 45, 7, 89, 45, 67]
Output:
67
2. Longest Substring Without Repeating Characters
Scenario: A text processing system needs to identify the longest continuous sequence of unique characters.
Find the length of the longest substring without duplicate characters.
Input:
abcabcbb
Output:
3
3. Move All Zeros to the End
Scenario: An application stores numerical data in an array. Move all zeros to the end while maintaining the relative order of non-zero elements.
Input:
[0, 4, 0, 2, 7, 0, 9]
Output:
[4, 2, 7, 9, 0, 0, 0]
4. Find the Missing Number
Scenario: A student attendance system stores roll numbers from 1 to N. One roll number is missing.
Find the missing number.
Input:
N = 5
Array = [1, 2, 4, 5]
Output:
3
5. Maximum Sum of a Fixed-Size Subarray
Scenario: A stock analysis application tracks daily profits. Find the maximum total profit over any three consecutive days.
Input:
[2, 1, 5, 1, 3, 2]
K = 3
Output:
9
6. Check Whether Two Strings Are Anagrams
Scenario: A search application needs to determine whether two words contain exactly the same characters with the same frequency.
Input:
String 1 = listen
String 2 = silent
Output:
True
7. First Non-Repeating Character
Scenario: A messaging application needs to identify the first character that appears only once in a given message.
Input:
aabbcdeeff
Output:
c
8. Search in a Sorted Array
Scenario: A library management system stores book IDs in sorted order. Find the position of a given book ID using an efficient searching algorithm.
Input:
Array = [10, 20, 30, 40, 50, 60]
Target = 40
Output:
3
Use 0-based indexing. Target complexity: O(log n).
9. Merge Two Sorted Arrays
Scenario: Two departments maintain sorted employee ID lists. Merge both lists into one sorted array without sorting the final array again.
Input:
Array 1 = [1, 3, 5, 7]
Array 2 = [2, 4, 6, 8]
Output:
[1, 2, 3, 4, 5, 6, 7, 8]
10. Longest Consecutive Sequence
Scenario: A data analytics system receives unordered numerical records. Find the length of the longest sequence of consecutive integers, regardless of their positions in the array.
Input:
[100, 4, 200, 1, 3, 2]
Output:
4
The longest sequence is 1, 2, 3, 4. Target complexity: O(n).
Q11. Trapping Rain Water
Scenario:
A construction company analyzes building structures represented by vertical bars of different heights. After rainfall, water gets trapped between the bars.
Given an array representing bar heights, calculate the total amount of water that can be trapped.
Input
height = [4, 2, 0, 3, 2, 5]
Output
9
Expected concepts: Two Pointers, Prefix/Suffix Maximums
Q12. Minimum Window Substring
Scenario:
A text search application needs to find the smallest continuous substring of a given string that contains all characters of another string, including their required frequencies.
Given strings s and t, return the minimum window substring of s that contains all characters of t. If no such substring exists, return an empty string.
Input
s = "ADOBECODEBANC"
t = "ABC"
Output
"BANC"
Expected concepts: Sliding Window, HashMap, Character Frequency
Q13. Largest Rectangle in Histogram
Scenario:
A warehouse stores boxes in adjacent columns of different heights. Find the largest rectangular area that can be formed using consecutive columns.
Given an array representing histogram bar heights, return the maximum rectangular area.
Input
heights = [2, 1, 5, 6, 2, 3]
Output
10
Expected concepts: Stack, Monotonic Stack
Q14. Longest Increasing Subsequence
Scenario:
A performance monitoring system records daily scores. It needs to find the longest sequence of scores that strictly increases, while allowing values to be skipped.
Given an integer array, return the length of the longest strictly increasing subsequence.
Input
nums = [10, 9, 2, 5, 3, 7, 101, 18]
Output
4
Explanation:
One possible longest increasing subsequence is:
[2, 3, 7, 18]
Expected concepts: Dynamic Programming, Binary Search
Q15. Coin Change – Minimum Coins
Scenario:
A payment system must return an exact amount using available coin denominations. Determine the minimum number of coins required to make the target amount.
Given an array of coin denominations and a target amount, return the minimum number of coins needed. If the amount cannot be formed, return -1.
You may use each denomination unlimited times.
Input
coins = [1, 3, 4]
amount = 6
Output
2
Explanation:
3 + 3 = 6
Expected concepts: Dynamic Programming, Optimization
Q16. Longest Substring with At Most K Distinct Characters
Scenario:
A text analytics application processes user activity strings. It needs to identify the longest continuous substring containing at most K distinct characters.
Given a string s and an integer k, find the length of the longest substring that contains at most k distinct characters.
Input
s = "aabacbebebe"
k = 3
Output
7
Expected concepts: Sliding Window, HashMap
Q17. Minimum Number of Platforms
Scenario:
A railway station needs to determine the minimum number of platforms required so that no arriving train has to wait.
Given arrival and departure times of trains, find the minimum number of platforms required at the station.
Input
Arrival   = [900, 940, 950, 1100, 1500, 1800]
Departure = [910, 1200, 1120, 1130, 1900, 2000]
Output
3
Expected concepts: Sorting, Greedy Algorithm, Two Pointers
Q18. Find the Median of Two Sorted Arrays
Scenario:
A data analytics application stores sorted datasets from two different sources. It needs to calculate the median of the combined dataset without merging the arrays completely.
Given two sorted arrays, find the median of the combined sorted array.
Input
arr1 = [1, 3]
arr2 = [2]
Output
2.0
Input 2
arr1 = [1, 2]
arr2 = [3, 4]
Output 2
2.5
Expected concepts: Binary Search, Array Partitioning
Target complexity: O(log(min(m, n)))
Q19. Subarray Sum Equals K
Scenario:
A financial application stores daily transaction values. It needs to identify the number of continuous periods whose total transaction value equals a given target.
Given an integer array and an integer k, find the total number of continuous subarrays whose sum equals k.
Input
arr = [1, 2, 3, -2, 2]
k = 3
Output
4
Expected concepts: Prefix Sum, HashMap
Q20. Word Ladder – Shortest Transformation Sequence
Scenario:
A language learning application allows users to transform one word into another by changing exactly one character at a time.
Every intermediate word must exist in a given dictionary.
Find the shortest transformation sequence length from beginWord to endWord.
Input
beginWord = "hit"
endWord = "cog"

wordList = [
    "hot", "dot", "dog",
    "lot", "log", "cog"
]
Output
5
Explanation:
One shortest transformation is:
hit → hot → dot → dog → cog
Expected concepts: Graph, BFS, HashSet
Target complexity: Approximately O(N × L²) with a straightforward optimized word-pattern BFS, where N is the number of dictionary words and L is word length.
