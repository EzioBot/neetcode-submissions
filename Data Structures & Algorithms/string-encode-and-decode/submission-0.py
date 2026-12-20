class Solution:

    def encode(self, strs: List[str]) -> str:
        """
        :type strs: List[str]
        :rtype: str
        """
        res = ""

        for s in strs:
            res += str(len(s)) + "#" + s

        return res

    def decode(self, s: str) -> List[str]:
        """
        :type s: str
        :rtype: List[str]
        """
        res = []
        i = 0

        while i < len(s):
            j = i

            # Find the separator.
            while s[j] != "#":
                j += 1

            # Get the length of the string.
            length = int(s[i:j])

            # Extract the original string.
            res.append(s[j + 1:j + 1 + length])

            # Move to the next encoded string.
            i = j + 1 + length

        return res
