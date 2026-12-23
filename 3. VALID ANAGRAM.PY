# Given two strings s and t, return true if t is an anagram of s,
# and false otherwise.

# Example 1:
# Input: s = "anagram", t = "nagaram"
# Output: true

# Example 2:
# Input: s = "rat", t = "car"
# Output: false
from collections import Counter
def anagram(s, t):
    s1 = Counter(s)
    s2 = Counter(t)
    return s1 == s2
print(anagram(s = "rat", t = "tar"))