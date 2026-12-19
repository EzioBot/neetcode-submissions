class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        dic = {}

        for char in s:
            dic[char] = dic.get(char, 0) + 1

        for char in t:
            if char not in dic:
                return False

            dic[char] -= 1

            if dic[char] < 0:
                return False

        return True